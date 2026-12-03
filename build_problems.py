import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_BASE = BASE_DIR.parent / "2026牛客暑期多校训练营"
STDS_DIR = BASE_DIR / "stds"
DATA_DIR = BASE_DIR / "data"


def get_pages_text(pdf_path: Path):
    txt = subprocess.check_output(["pdftotext", str(pdf_path), "-"], text=True, errors="ignore")
    pages = txt.split("\x0c")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def split_pdf_ranges(pdf_path: Path, ranges: dict, out_dir: Path):
    """ranges: {pid: [page_nums_1based, ...]}"""
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pdfsplit_") as tmp:
        subprocess.run(
            ["pdfseparate", str(pdf_path), os.path.join(tmp, "p-%04d.pdf")],
            check=True,
            capture_output=True,
        )
        for pid, pnums in ranges.items():
            if not pnums:
                continue
            src_files = [os.path.join(tmp, f"p-{n:04d}.pdf") for n in pnums if os.path.exists(os.path.join(tmp, f"p-{n:04d}.pdf"))]
            if not src_files:
                continue
            dst = out_dir / f"{pid}.pdf"
            if len(src_files) == 1:
                shutil.copyfile(src_files[0], dst)
            else:
                subprocess.run(["pdfunite", *src_files, str(dst)], check=True, capture_output=True)


def detect_statement_ranges(pages, valid_ids):
    starts = {}
    for pno, content in enumerate(pages, 1):
        lines = [l.strip() for l in content.splitlines() if l.strip()]
        # Skip submission notes header if present
        filtered = [l for l in lines if not l.startswith(("Submission notes", "rules.", "<bits/stdc++.h>", "(5) use i++"))][:12]
        head = "\n".join(filtered)
        m = re.search(r"(?:^|\n)\s*(?:Problem\s+|题目\s*)?([A-N])(?:\s*[\.\-\:：]|\s+\S)", head)
        if m:
            pid = m.group(1)
            if pid in valid_ids and pid not in starts:
                starts[pid] = pno

    ordered = sorted(starts.items(), key=lambda x: x[1])
    ranges = {}
    total = len(pages)
    for i, (pid, st) in enumerate(ordered):
        en = ordered[i + 1][1] - 1 if i + 1 < len(ordered) else total
        ranges[pid] = list(range(st, en + 1))
    return ranges


def detect_editorial_ranges(pages, valid_ids):
    cur_pid = None
    ranges = {}
    for pno, content in enumerate(pages, 1):
        lines = [l.strip() for l in content.splitlines() if l.strip()][:6]
        matched = None
        for l in lines:
            # Match "A - Title", "A. Title", "Problem A", "A: Title", "A Title"
            m = re.match(r"^(?:Problem\s+|题目\s*)?([A-N])\s*(?:[\-\.\:：—–]|\s+[A-Za-z\u4e00-\u9fff])", l)
            if m and m.group(1) in valid_ids:
                # Avoid false match on overview page like "概况"
                if any(k in "\n".join(lines[:2]) for k in ("概况", "目录", "Contents", "Overview")):
                    continue
                matched = m.group(1)
                break
        if matched:
            cur_pid = matched
        if cur_pid:
            ranges.setdefault(cur_pid, []).append(pno)
    return ranges


def extract_samples_from_text(text: str):
    """Extract (input, output) pairs from statement text."""
    # Remove page footers like "Page 1 of 21"
    cleaned = re.sub(r"(?m)^Page\s+\d+\s+of\s+\d+\s*$", "", text)
    cleaned = re.sub(r"(?m)^第\s*\d+\s*页.*$", "", cleaned)

    # Find pairs of (standard input / 标准输入 / 样例输入) and (standard output / 标准输出 / 样例输出)
    pattern = re.compile(
        r"(?:standard\s+input|标准输入|样例输入\s*\d*|示例输入\s*\d*)\s*\n(.*?)\n\s*(?:standard\s+output|标准输出|样例输出\s*\d*|示例输出\s*\d*)\s*\n(.*?)(?=\n\s*(?:standard\s+input|标准输入|样例输入|示例输入|Note|提示|说明|解释|Explanation|Hint|Scoring)\b|\Z)",
        re.S | re.I,
    )
    samples = []
    for m in pattern.finditer(cleaned):
        inp = m.group(1).strip("\r\n")
        out = m.group(2).strip("\r\n")
        if inp or out:
            samples.append({"input": inp + "\n", "output": out + "\n"})
    return samples


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    summary = {}
    for r in range(1, 11):
        rkey = f"round{r:02d}"
        rdir = STDS_DIR / rkey
        valid_ids = sorted(
            {p.stem.upper() for p in rdir.rglob("*") if p.is_file() and p.suffix.lower() in (".cpp", ".cc", ".cxx", ".c", ".py")}
        )
        stmt_pdf = PDF_BASE / "中文题面" / f"第{r:02d}场-中文题面.pdf"
        edit_pdf = PDF_BASE / "题解" / f"第{r:02d}场-题解.pdf"

        stmt_pages = get_pages_text(stmt_pdf)
        stmt_ranges = detect_statement_ranges(stmt_pages, valid_ids)
        split_pdf_ranges(stmt_pdf, stmt_ranges, DATA_DIR / rkey / "statements")

        edit_pages = get_pages_text(edit_pdf)
        edit_ranges = detect_editorial_ranges(edit_pages, valid_ids)
        split_pdf_ranges(edit_pdf, edit_ranges, DATA_DIR / rkey / "editorials")

        # Special case: Round 6 Problem E separate editorial PDF
        if r == 6:
            e_pdf = PDF_BASE / "题解" / "第06场-E题题解.pdf"
            if e_pdf.is_file():
                shutil.copyfile(e_pdf, DATA_DIR / rkey / "editorials" / "E.pdf")

        # Extract samples per problem
        samples_dir = DATA_DIR / rkey / "samples"
        samples_dir.mkdir(parents=True, exist_ok=True)
        sample_cnt = 0
        for pid in valid_ids:
            pnums = stmt_ranges.get(pid, [])
            if pnums:
                prob_text = "\n".join(stmt_pages[n - 1] for n in pnums)
                samples = extract_samples_from_text(prob_text)
            else:
                samples = []
            if samples:
                sample_cnt += 1
            (samples_dir / f"{pid}.json").write_text(
                json.dumps(samples, ensure_ascii=False, indent=2), encoding="utf-8"
            )

        summary[rkey] = {
            "problems": len(valid_ids),
            "stmt_split": len(stmt_ranges),
            "edit_split": len(edit_ranges),
            "with_samples": sample_cnt,
        }
        print(f"{rkey}: problems={len(valid_ids)}, stmt_split={len(stmt_ranges)}, edit_split={len(edit_ranges)}, with_samples={sample_cnt}")


if __name__ == "__main__":
    main()
