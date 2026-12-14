"""Prints your progress from PROGRESS.md."""
import pathlib, re

text = (pathlib.Path(__file__).resolve().parent.parent / "PROGRESS.md").read_text(encoding="utf-8")
sections = re.split(r"^## ", text, flags=re.M)[1:]
total_done = total_all = 0
for sec in sections:
    name = sec.splitlines()[0]
    done = len(re.findall(r"^- \[[xX]\]", sec, flags=re.M))
    allp = len(re.findall(r"^- \[[ xX]\]", sec, flags=re.M))
    total_done += done; total_all += allp
    bar = "#" * done + "-" * (allp - done)
    print(f"{name:<45} [{bar}] {done}/{allp}")
print(f"\nTotal: {total_done}/{total_all} ({100 * total_done // max(total_all, 1)}%)")
