from pathlib import Path

LINE = "Monday drip was slow at 7:03 because you hit snooze 4 times; if you're union, I'm union."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
