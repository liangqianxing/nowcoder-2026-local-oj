import os
import subprocess
import tempfile
import time
import shutil
import difflib
from pathlib import Path

GXX = shutil.which("g++") or "/opt/homebrew/bin/g++"
PYTHON = shutil.which("python3") or "python3"


def compile_code(code: str, lang: str, workdir: str, name: str = "main"):
    """Compile source code and return (run_cmd, ce_error)."""
    if lang in ("cpp20", "cpp17", "cpp"):
        src = os.path.join(workdir, f"{name}.cpp")
        exe = os.path.join(workdir, name)
        with open(src, "w", encoding="utf-8") as f:
            f.write(code)
        std_flag = "-std=c++20" if lang == "cpp20" else "-std=c++17"
        cmd = [GXX, std_flag, "-O2", "-pipe", src, "-o", exe]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if proc.returncode != 0:
            return None, proc.stderr or proc.stdout or "Compilation failed"
        return [exe], None
    elif lang in ("python3", "py"):
        src = os.path.join(workdir, f"{name}.py")
        with open(src, "w", encoding="utf-8") as f:
            f.write(code)
        return [PYTHON, src], None
    else:
        return None, f"Unsupported language: {lang}"


def run_once(cmd, stdin_data: str, time_limit_ms: int = 2000):
    """Run compiled command with stdin and time limit."""
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            input=stdin_data,
            capture_output=True,
            text=True,
            timeout=time_limit_ms / 1000.0,
        )
        elapsed_ms = int((time.perf_counter() - t0) * 1000)
        if proc.returncode != 0:
            return {
                "status": "RE",
                "time_ms": elapsed_ms,
                "stdout": proc.stdout,
                "stderr": proc.stderr,
                "returncode": proc.returncode,
            }
        return {
            "status": "OK",
            "time_ms": elapsed_ms,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "returncode": 0,
        }
    except subprocess.TimeoutExpired:
        elapsed_ms = int((time.perf_counter() - t0) * 1000)
        return {
            "status": "TLE",
            "time_ms": elapsed_ms,
            "stdout": "",
            "stderr": f"Time Limit Exceeded ({time_limit_ms} ms)",
            "returncode": -1,
        }


def normalize_lines(s: str):
    lines = [line.rstrip() for line in s.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def compare_outputs(expected: str, actual: str, mode: str = "ignore_trailing"):
    if mode == "tokens":
        return expected.split() == actual.split()
    return normalize_lines(expected) == normalize_lines(actual)


def make_diff(expected: str, actual: str, max_lines: int = 40):
    exp_lines = normalize_lines(expected)
    act_lines = normalize_lines(actual)
    diff = list(
        difflib.unified_diff(
            exp_lines, act_lines, fromfile="expected", tofile="actual", lineterm=""
        )
    )
    if len(diff) > max_lines:
        diff = diff[:max_lines] + [f"... ({len(diff) - max_lines} more lines)"]
    return "\n".join(diff)


def judge_testcases(code: str, lang: str, testcases: list, time_limit_ms: int = 2000, compare_mode: str = "ignore_trailing"):
    """Judge code against explicit input/output testcases."""
    with tempfile.TemporaryDirectory(prefix="local_oj_") as workdir:
        cmd, ce = compile_code(code, lang, workdir, "user")
        if ce:
            return {"verdict": "CE", "compile_error": ce, "cases": [], "max_time_ms": 0}

        results = []
        overall = "AC"
        max_time = 0
        for idx, tc in enumerate(testcases, 1):
            inp = tc.get("input", "")
            exp = tc.get("output", "")
            res = run_once(cmd, inp, time_limit_ms)
            max_time = max(max_time, res["time_ms"])
            if res["status"] != "OK":
                verdict = res["status"]
                diff = ""
            elif compare_outputs(exp, res["stdout"], compare_mode):
                verdict = "AC"
                diff = ""
            else:
                verdict = "WA"
                diff = make_diff(exp, res["stdout"])
            if verdict != "AC" and overall == "AC":
                overall = verdict
            results.append({
                "case": idx,
                "verdict": verdict,
                "time_ms": res["time_ms"],
                "input": inp[:1000],
                "expected": exp[:1000],
                "actual": res["stdout"][:1000],
                "stderr": res["stderr"][:1000],
                "diff": diff,
            })
        return {"verdict": overall, "compile_error": "", "cases": results, "max_time_ms": max_time}


def judge_with_std(
    user_code: str,
    user_lang: str,
    std_path: str,
    inputs: list = None,
    gen_code: str = "",
    gen_rounds: int = 10,
    time_limit_ms: int = 2000,
    compare_mode: str = "ignore_trailing",
):
    """Judge user code against an official std solution using given inputs or a Python generator."""
    std_file = Path(std_path)
    if not std_file.is_file():
        return {"verdict": "SE", "compile_error": f"Std file not found: {std_path}", "cases": [], "max_time_ms": 0}

    std_code = std_file.read_text(encoding="utf-8", errors="replace")
    std_lang = "python3" if std_file.suffix == ".py" else "cpp20"

    with tempfile.TemporaryDirectory(prefix="local_oj_std_") as workdir:
        user_cmd, user_ce = compile_code(user_code, user_lang, workdir, "user")
        if user_ce:
            return {"verdict": "CE", "compile_error": f"[User CE]\n{user_ce}", "cases": [], "max_time_ms": 0}

        std_cmd, std_ce = compile_code(std_code, std_lang, workdir, "std")
        if std_ce:
            return {"verdict": "SE", "compile_error": f"[Std CE]\n{std_ce}", "cases": [], "max_time_ms": 0}

        test_inputs = list(inputs or [])
        if gen_code.strip():
            gen_cmd, gen_ce = compile_code(gen_code, "python3", workdir, "gen")
            if gen_ce:
                return {"verdict": "SE", "compile_error": f"[Gen Error]\n{gen_ce}", "cases": [], "max_time_ms": 0}
            for _ in range(min(max(1, int(gen_rounds)), 200)):
                gres = run_once(gen_cmd, "", 3000)
                if gres["status"] != "OK":
                    return {"verdict": "SE", "compile_error": f"[Generator Failed]\n{gres['stderr']}", "cases": [], "max_time_ms": 0}
                test_inputs.append(gres["stdout"])

        results = []
        overall = "AC"
        max_time = 0
        for idx, inp in enumerate(test_inputs, 1):
            std_res = run_once(std_cmd, inp, max(time_limit_ms * 2, 5000))
            if std_res["status"] != "OK":
                results.append({
                    "case": idx,
                    "verdict": "SE",
                    "time_ms": 0,
                    "input": inp[:1000],
                    "expected": "",
                    "actual": "",
                    "stderr": f"Std failed ({std_res['status']}): {std_res['stderr'][:500]}",
                    "diff": "",
                })
                overall = "SE"
                break

            user_res = run_once(user_cmd, inp, time_limit_ms)
            max_time = max(max_time, user_res["time_ms"])
            if user_res["status"] != "OK":
                verdict = user_res["status"]
                diff = ""
            elif compare_outputs(std_res["stdout"], user_res["stdout"], compare_mode):
                verdict = "AC"
                diff = ""
            else:
                verdict = "WA"
                diff = make_diff(std_res["stdout"], user_res["stdout"])

            results.append({
                "case": idx,
                "verdict": verdict,
                "time_ms": user_res["time_ms"],
                "input": inp[:1000],
                "expected": std_res["stdout"][:1000],
                "actual": user_res["stdout"][:1000],
                "stderr": user_res["stderr"][:1000],
                "diff": diff,
            })
            if verdict != "AC":
                overall = verdict
                if gen_code.strip():
                    break  # Stop stress test on first counterexample

        return {"verdict": overall, "compile_error": "", "cases": results, "max_time_ms": max_time}
