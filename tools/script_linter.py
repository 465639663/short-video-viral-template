#!/usr/bin/env python3
"""
Short Video Retention Script Linter (Zero-Dependency)
-----------------------------------------------------
Checks a short-form video script (.txt / .md) against empirical retention rules:
  1. Banned weak openers (greetings, preambles, attention begging)
  2. First-3-second specificity (concrete numbers, amounts, second-person address)
  3. Estimated speaking duration & pacing (CN ~4.5 chars/s, EN ~165 WPM)
  4. 4-second beat limit (flags any single paragraph/beat exceeding 4s)
  5. 5-8s Rehook density (checks for mid-video turns/tension markers)
  6. Exit-cue blacklist & Loop ending hint

Usage:
  python3 tools/script_linter.py examples/sample-script.txt --target 33
"""

import argparse
import re
import sys
from pathlib import Path

BANNED_OPENERS = [
    "大家好", "哈喽", "欢迎来到", "今天我想", "今天我们", "本期视频",
    "这期视频", "先别划走", "别划走", "一定要看到最后", "看到最后",
    "点赞关注", "点赞收藏", "hey guys", "welcome back", "in today's video",
    "in this video", "stop scrolling", "watch until the end", "don't scroll",
]

EXIT_CUES = [
    "总结一下", "综上所述", "谢谢观看", "感谢观看", "下期再见", "拜拜",
    "记得点赞", "一键三连", "关注我", "thanks for watching", "in conclusion",
    "to summarize", "follow for more", "like and subscribe",
]

REHOOK_MARKERS = [
    "但是", "不过", "然而", "结果", "没想到", "更离谱", "真正", "其实",
    "可", "直到", "反过来", "问题在于", "但", "转折", "真相",
    "but", "however", "turns out", "until", "instead", "except", "plot twist",
    "here's the catch", "the real reason",
]

CN_NUM_WORDS = "零一二两三四五六七八九十百千万亿%"
SECOND_PERSON = ["你", "你们", "你的", "you", "your", "you're"]


def strip_annotations(line: str) -> str:
    """Remove structural tags like [Hook] or (画面...) before timing."""
    line = re.sub(r"\[[^\]]+\]", "", line)
    line = re.sub(r"（[^）]+）", "", line)
    line = re.sub(r"\([^)]+\)", "", line)
    return line.strip()


def estimate_seconds(text: str, cn_cps: float = 4.5, en_wpm: float = 165.0) -> float:
    """Estimate spoken duration for mixed Chinese/English text."""
    cn_chars = re.findall(r"[\u4e00-\u9fff]", text)
    en_words = re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", text)
    cn_sec = len(cn_chars) / cn_cps
    en_sec = len(en_words) / (en_wpm / 60.0)
    return cn_sec + en_sec


def has_specificity(text: str) -> bool:
    """Check if the hook contains concrete numbers, currency, or time anchors."""
    if re.search(r"\d+", text):
        return True
    if any(ch in text for ch in ["块", "元", "万", "亿", "$", "¥", "%", "天", "秒", "年", "小时", "倍"]):
        return True
    if sum(1 for ch in text if ch in CN_NUM_WORDS) >= 2:
        return True
    return False


def lint_script(path: Path, target_sec: float) -> int:
    raw_lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()]
    beats = []
    for ln in raw_lines:
        if not ln or ln.startswith("#"):
            continue
        spoken = strip_annotations(ln)
        if spoken:
            beats.append((ln, spoken))

    if not beats:
        print("ERROR: No spoken lines found in script.")
        return 1

    issues = []
    warnings = []
    passes = []

    print(f"=== SHORT VIDEO RETENTION LINTER · {path.name} ===\n")

    t = 0.0
    first_3s_text = []
    rehook_times = []
    beat_timings = []

    for idx, (raw, spoken) in enumerate(beats, 1):
        dur = estimate_seconds(spoken)
        start = t
        end = t + dur
        beat_timings.append((idx, start, dur, spoken))

        if start < 3.0:
            first_3s_text.append(spoken)

        lower_spoken = spoken.lower()
        has_rehook = any(m in lower_spoken for m in REHOOK_MARKERS) or "[rehook]" in raw.lower()
        if idx > 1 and has_rehook:
            rehook_times.append(start)

        flag = ""
        if dur > 4.2:
            flag = "  <-- [WARN] >4s single beat (split or cut visual)"
            warnings.append(f"Beat #{idx} ({start:.1f}s) runs {dur:.1f}s (>4s). Split line or insert visual cut.")

        print(f"  {start:5.1f}s | {dur:4.1f}s | {spoken}{flag}")
        t = end

    total_sec = t
    hook_block = " ".join(first_3s_text)
    hook_lower = hook_block.lower()
    last_line = beats[-1][1]
    last_lower = last_line.lower()

    print("\n--- DIAGNOSTIC CHECKS ---")

    # 1. Banned opener check
    hit_openers = [b for b in BANNED_OPENERS if b in hook_lower]
    if hit_openers:
        issues.append(f"DEALBREAKER: Banned weak opener detected in first 3s: {hit_openers}")
    else:
        passes.append("PASS: No banned greeting/preamble/begging in first 3s.")

    # 2. Hook specificity check
    if has_specificity(hook_block):
        passes.append("PASS: First 3s contains concrete specificity (numbers/amounts/time).")
    else:
        warnings.append("WARN: First 3s lacks concrete numbers/amounts/time anchors (Specificity).")

    # 3. Second-person address check
    if any(p in hook_lower for p in SECOND_PERSON):
        passes.append("PASS: Uses direct second-person address ('你' / 'you') early.")

    # 4. Rehook cadence check (for videos > 15s)
    if total_sec >= 15.0:
        expected_rehooks = max(1, int((total_sec - 8.0) // 8.0))
        if len(rehook_times) >= expected_rehooks:
            passes.append(
                f"PASS: Found {len(rehook_times)} Rehook turn(s) at "
                + ", ".join(f"{rt:.1f}s" for rt in rehook_times)
            )
        else:
            warnings.append(
                f"WARN: Only {len(rehook_times)} Rehook turn(s) found for a {total_sec:.1f}s script "
                f"(recommend >= {expected_rehooks}, roughly every 5-8s)."
            )

    # 5. Exit cue blacklist
    hit_exits = [e for e in EXIT_CUES if e in last_lower]
    if hit_exits:
        issues.append(f"FAIL: Exit cue detected in final line ({hit_exits}) — triggers early swipe-away.")
    else:
        passes.append("PASS: No early-exit cue words in final line.")

    # 6. Loop check (simple token overlap between last line and first line)
    first_tokens = set(re.findall(r"[\u4e00-\u9fff]{2}|[A-Za-z0-9]{3,}", beats[0][1].lower()))
    last_tokens = set(re.findall(r"[\u4e00-\u9fff]{2}|[A-Za-z0-9]{3,}", last_lower))
    has_loop_tag = "[loop]" in beats[-1][0].lower()
    if has_loop_tag or (first_tokens & last_tokens):
        passes.append("PASS: Ending connects back to opening for seamless Loop replay.")
    else:
        warnings.append("INFO: No obvious semantic Loop callback detected between last line and line 1.")

    # 7. Target duration check
    diff = total_sec - target_sec
    if abs(diff) <= 5.0:
        passes.append(f"PASS: Estimated duration {total_sec:.1f}s (target {target_sec:.1f}s).")
    else:
        warnings.append(
            f"INFO: Estimated duration {total_sec:.1f}s differs from target {target_sec:.1f}s by {diff:+.1f}s."
        )

    # Print results
    for p in passes:
        print(f"  [OK]   {p}")
    for w in warnings:
        print(f"  [WARN] {w}")
    for i in issues:
        print(f"  [FAIL] {i}")

    score = max(0, 100 - len(issues) * 25 - len(warnings) * 8)
    verdict = "STRONG" if score >= 80 and not issues else ("NEEDS POLISH" if score >= 60 else "REWRITE")
    print(f"\n=== SCORE: {score}/100 ({verdict}) | Total: ~{total_sec:.1f}s ===")
    return 1 if issues else 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Lint a short-form video script for viewer retention.")
    parser.add_argument("script", type=Path, help="Path to script file (.txt or .md)")
    parser.add_argument("--target", type=float, default=33.0, help="Target duration in seconds (default: 33)")
    args = parser.parse_args()

    if not args.script.exists():
        print(f"File not found: {args.script}", file=sys.stderr)
        sys.exit(2)

    sys.exit(lint_script(args.script, args.target))


if __name__ == "__main__":
    main()
