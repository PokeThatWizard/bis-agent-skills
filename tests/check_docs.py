"""Check the project entry points and local Markdown links without network access."""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def tracked_paths():
    output = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    return {ROOT / name for name in output.decode().split("\0") if name}


def anchors(text):
    # This project uses plain headings with unique titles.
    for title in re.findall(r"^#+ (.+)$", text, flags=re.MULTILINE):
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def main():
    tracked = tracked_paths()
    docs = {p: p.read_text(encoding="utf-8") for p in tracked if p.suffix == ".md"}
    errors = []
    count = 0
    for name in ("README.md", "AGENTS.md", "PROJECT_SPEC.md", "ENGINEERING_STRATEGY.md",
                 "PROJECT_HISTORY.md", "COMPATIBILITY.md", "docs/roadmap.md"):
        if not docs.get(ROOT / name, "").strip():
            errors.append(f"Missing project entry point {name}")
    for path, text in docs.items():
        for link in re.findall(r"\]\(([^ )]+)", text):
            if link.startswith(("https://", "http://", "mailto:")):
                continue
            count += 1
            name, _, fragment = link.partition("#")
            target = (path.parent / name).resolve() if name else path
            if target not in tracked or not target.is_file():
                errors.append(f"{path.name} references missing file {link}")
            elif fragment and fragment not in anchors(docs.get(target, "")):
                errors.append(f"{path.name} references missing heading {link}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(docs)} Markdown files and {count} local links")


if __name__ == "__main__":
    main()
