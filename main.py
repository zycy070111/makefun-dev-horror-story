"""Friday 5 p.m.: Deployed to Production, No Backup — make.fun entry for u-pad1221-the-one-sentence-dev-horror-story-767a61c9.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'On Friday at 5pm I deployed straight to production, the database had no backup, and the only error log was a single line: good luck.'

def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} chars, limit 200"
    write_entry(os.path.join(out_dir, "entry.txt"), LINE)

if __name__ == "__main__":
    main()
