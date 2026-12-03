import json
import os
import re
import urllib.request
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from judge import judge_testcases, judge_with_std

BASE_DIR = Path(__file__).resolve().parent
WORKSPACE_DIR = BASE_DIR.parent
STDS_DIR = BASE_DIR / "stds"
DATA_DIR = BASE_DIR / "data"
PDF_BASE = WORKSPACE_DIR / "2026牛客暑期多校训练营"
RECORDS_FILE = DATA_DIR / "records.json"
OBSIDIAN_RECORD_MD = Path("/Users/guenhao/Documents/Obsidian Vault/2026暑期牛客多校/02-牛客多校补题记录.md")


def load_records():
    if RECORDS_FILE.is_file():
        try:
            return json.loads(RECORDS_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def sync_records_to_obsidian(records: dict):
    if not OBSIDIAN_RECORD_MD.parent.is_dir():
        return
    ac_cnt = sum(1 for v in records.values() if v.get("status") == "ac")
    todo_cnt = sum(1 for v in records.values() if v.get("status") == "todo")
    lines = [
        "---",
        "tags:",
        "  - 牛客多校",
        "  - 补题记录",
        "  - 2026暑期多校",
        "---",
        "",
        "# ✅ 2026 暑期牛客多校补题记录",
        "",
        f"> 返回总览：[[00-牛客多校总览]] · 已补题：**{ac_cnt}** 题 · 待复盘：**{todo_cnt}** 题",
        "",
        "| 题目 | 状态 | 更新时间 | 思路 / 备注 |",
        "| --- | :---: | --- | --- |",
    ]
    status_label = {"ac": "✅ 已补题", "todo": "📌 待复盘", "unsolved": "⬜ 未完成"}
    for key in sorted(records.keys()):
        rec = records[key]
        st = status_label.get(rec.get("status", "unsolved"), "⬜ 未完成")
        note = (rec.get("note", "") or "").replace("\n", " ").replace("|", "\\|")
        title = rec.get("title", "")
        label = f"{key}" + (f" ({title})" if title else "")
        lines.append(f"| {label} | {st} | {rec.get('updated_at', '')} | {note} |")
    OBSIDIAN_RECORD_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Also sync checkmarks into 03-牛客多校难度分级总表.md and 04-牛客多校按算法专题分类.md
    icon_map = {"ac": "✅", "todo": "📌", "unsolved": "⬜"}
    for fname in ("03-牛客多校难度分级总表.md", "04-牛客多校按算法专题分类.md"):
        fpath = OBSIDIAN_RECORD_MD.parent / fname
        if not fpath.is_file():
            continue
        new_lines = []
        for line in fpath.read_text(encoding="utf-8").splitlines():
            m = re.search(r"\*\*R(\d{2})-([A-N])\*\*", line)
            if m and line.startswith("|"):
                rkey = f"round{m.group(1)}-{m.group(2)}"
                st = records.get(rkey, {}).get("status", "unsolved")
                icon = icon_map.get(st, "⬜")
                line = re.sub(r"^\|\s*(?:\[\s*[xX ]?\s*\]|✅|📌|⬜)\s*\|", f"| {icon} |", line)
            new_lines.append(line)
        fpath.write_text("\n".join(new_lines) + "\n", encoding="utf-8")


def list_contests():
    sb_file = DATA_DIR / "scoreboard.json"
    sb_map = json.loads(sb_file.read_text(encoding="utf-8")) if sb_file.is_file() else {}
    contests = []
    for r in range(1, 11):
        rkey = f"round{r:02d}"
        rdir = STDS_DIR / rkey
        rsb = sb_map.get(rkey, {})
        problems = []
        if rdir.is_dir():
            for p in sorted(rdir.rglob("*"), key=lambda x: x.stem.upper()):
                if p.is_file() and p.suffix.lower() in (".cpp", ".cc", ".cxx", ".c", ".py"):
                    pid = p.stem.upper()
                    samples_file = DATA_DIR / rkey / "samples" / f"{pid}.json"
                    scnt = 0
                    if samples_file.is_file():
                        try:
                            scnt = len(json.loads(samples_file.read_text(encoding="utf-8")))
                        except Exception:
                            scnt = 0
                    meta = rsb.get(pid, {})
                    problems.append({
                        "id": pid,
                        "title": meta.get("title", ""),
                        "ac": meta.get("ac", 0),
                        "submit_persons": meta.get("submit_persons", 0),
                        "name": p.name,
                        "std_rel": str(p.relative_to(STDS_DIR)),
                        "statement_url": f"/pdf/statement/{r:02d}/{pid}",
                        "editorial_url": f"/pdf/editorial/{r:02d}/{pid}",
                        "sample_count": scnt,
                    })
        contests.append({
            "round": r,
            "key": rkey,
            "title": f"2026牛客暑期多校第 {r:02d} 场",
            "problems": problems,
        })
    return contests


class JudgeHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_pdf(self, path: Path):
        if not path.is_file():
            self.send_error(404, "PDF not found")
            return
        data = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            html = (BASE_DIR / "index.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return

        if parsed.path == "/api/contests":
            self._send_json({"contests": list_contests()})
            return

        if parsed.path == "/api/records":
            self._send_json({"records": load_records()})
            return

        if parsed.path == "/api/samples":
            qs = parse_qs(parsed.query)
            r = qs.get("round", ["01"])[0].zfill(2)
            pid = qs.get("pid", ["A"])[0].upper()
            f = DATA_DIR / f"round{r}" / "samples" / f"{pid}.json"
            if f.is_file():
                samples = json.loads(f.read_text(encoding="utf-8"))
            else:
                samples = []
            self._send_json({"samples": samples})
            return

        if parsed.path == "/api/gen":
            qs = parse_qs(parsed.query)
            r = qs.get("round", ["01"])[0].zfill(2)
            pid = qs.get("pid", ["A"])[0].upper()
            f = DATA_DIR / f"round{r}" / "gens" / f"{pid}.py"
            code = f.read_text(encoding="utf-8") if f.is_file() else ""
            self._send_json({"gen_code": code})
            return

        if parsed.path.startswith("/pdf/statement/"):
            parts = parsed.path.strip("/").split("/")
            r = parts[2]
            pid = parts[3].upper() if len(parts) > 3 else ""
            single = DATA_DIR / f"round{r}" / "statements" / f"{pid}.pdf"
            fallback = PDF_BASE / "中文题面" / f"第{r}场-中文题面.pdf"
            self._send_pdf(single if single.is_file() else fallback)
            return

        if parsed.path.startswith("/pdf/editorial/"):
            parts = parsed.path.strip("/").split("/")
            r = parts[2]
            pid = parts[3].upper() if len(parts) > 3 else ""
            single = DATA_DIR / f"round{r}" / "editorials" / f"{pid}.pdf"
            fallback = PDF_BASE / "题解" / f"第{r}场-题解.pdf"
            self._send_pdf(single if single.is_file() else fallback)
            return

        if parsed.path == "/api/std_code":
            qs = parse_qs(parsed.query)
            rel = qs.get("rel", [""])[0]
            target = (STDS_DIR / rel).resolve()
            if not str(target).startswith(str(STDS_DIR.resolve())) or not target.is_file():
                self._send_json({"error": "Invalid std path"}, 400)
                return
            self._send_json({"code": target.read_text(encoding="utf-8", errors="replace")})
            return

        self._send_json({"error": "Not found"}, 404)

    def do_POST(self):
        parsed = urlparse(self.path)
        try:
            body = self._read_json()
        except Exception as e:
            self._send_json({"error": f"Invalid JSON: {e}"}, 400)
            return

        if parsed.path == "/api/judge/cases":
            res = judge_testcases(
                code=body.get("code", ""),
                lang=body.get("lang", "cpp20"),
                testcases=body.get("testcases", []),
                time_limit_ms=int(body.get("time_limit_ms", 2000)),
                compare_mode=body.get("compare_mode", "ignore_trailing"),
            )
            self._send_json(res)
            return

        if parsed.path == "/api/judge/std":
            rel = body.get("std_rel", "")
            target = (STDS_DIR / rel).resolve()
            if not str(target).startswith(str(STDS_DIR.resolve())) or not target.is_file():
                self._send_json({"verdict": "SE", "compile_error": "请选择有效的官方标程文件", "cases": [], "max_time_ms": 0})
                return
            res = judge_with_std(
                user_code=body.get("code", ""),
                user_lang=body.get("lang", "cpp20"),
                std_path=str(target),
                inputs=body.get("inputs", []),
                gen_code=body.get("gen_code", ""),
                gen_rounds=int(body.get("gen_rounds", 10)),
                time_limit_ms=int(body.get("time_limit_ms", 2000)),
                compare_mode=body.get("compare_mode", "ignore_trailing"),
            )
            self._send_json(res)
            return

        if parsed.path == "/api/records":
            key = body.get("key", "").strip()
            if not key:
                self._send_json({"error": "Missing record key"}, 400)
                return
            records = load_records()
            records[key] = {
                "status": body.get("status", "ac"),
                "title": body.get("title", ""),
                "lang": body.get("lang", "cpp20"),
                "code": body.get("code", ""),
                "note": body.get("note", ""),
                "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
            RECORDS_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
            sync_records_to_obsidian(records)
            self._send_json({"ok": True, "record": records[key], "records": records})
            return

        if parsed.path == "/api/push_cph":
            payload = json.dumps({
                "name": body.get("name", "Problem"),
                "group": body.get("group", "2026 Nowcoder Multi-University"),
                "url": body.get("url", "http://127.0.0.1:8765"),
                "interactive": False,
                "memoryLimit": 1024,
                "timeLimit": int(body.get("timeLimit", 2000)),
                "tests": body.get("tests", []),
                "testType": "single",
                "input": {"type": "stdin"},
                "output": {"type": "stdout"},
                "languages": {"java": {"mainClass": "Main", "taskClass": "Task"}},
                "batch": {"id": "local-oj", "size": 1},
            }, ensure_ascii=False).encode("utf-8")
            ports = [27121, 10043, 10045, 12345, 4244, 6174]
            sent = []
            for port in ports:
                try:
                    req = urllib.request.Request(
                        f"http://127.0.0.1:{port}/",
                        data=payload,
                        headers={"Content-Type": "application/json"},
                        method="POST",
                    )
                    urllib.request.urlopen(req, timeout=0.6).read()
                    sent.append(port)
                except Exception:
                    pass
            if sent:
                self._send_json({"ok": True, "ports": sent})
            else:
                self._send_json({"ok": False, "error": "未检测到正在监听的 CPH / CP Editor / IDE 插件（已尝试端口 27121, 10043, 10045, 12345）"})
            return

        self._send_json({"error": "Not found"}, 404)


def main():
    port = int(os.environ.get("LOCAL_OJ_PORT", "8765"))
    server = HTTPServer(("127.0.0.1", port), JudgeHandler)
    print(f"Local OJ running at http://127.0.0.1:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
