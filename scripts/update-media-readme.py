from pathlib import Path
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
VIDEO_EXTS = {".mp4", ".webm", ".mov"}

def label(path: Path) -> str:
    return path.stem.replace("-", " ").replace("_", " ").strip().title()

def repo_link(path: Path) -> str:
    return quote(path.relative_to(ROOT).as_posix(), safe="/")

def image_section() -> str:
    files = sorted(
        p for p in (ROOT / "media" / "images").rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )
    if not files:
        return "_No screenshots have been added yet._"
    return "\n\n".join(
        f'### {label(p)}\n\n![{label(p)}]({repo_link(p)})'
        for p in files
    )

def video_section() -> str:
    folders = ROOT / "media" / "videos"
    files = sorted(
        p for p in folders.rglob("*")
        if p.is_file() and p.suffix.lower() in VIDEO_EXTS
    )
    items = []
    for p in files:
        category = p.parent.name.replace("-", " ").title()
        items.append(f'- **{label(p)}** ({category}) — [Watch video]({repo_link(p)})')

    external = folders / "EXTERNAL_VIDEO_LINKS.md"
    if external.exists():
        content = external.read_text(encoding="utf-8")
        # Preserve manually maintained external-link entries, excluding the template text.
        lines = content.splitlines()
        entries = []
        current = []
        for line in lines:
            if line.startswith("- **"):
                if current:
                    entries.append("\n".join(current))
                current = [line]
            elif current and (line.startswith("  - ") or not line.strip()):
                current.append(line)
            elif current:
                entries.append("\n".join(current))
                current = []
        if current:
            entries.append("\n".join(current))
        items.extend(entry for entry in entries if "Paste the share link" not in entry)

    return "\n".join(items) if items else "_No demonstrations have been added yet._"

def replace_block(text: str, name: str, content: str) -> str:
    start = f"<!-- AUTO-GENERATED: {name} START -->"
    end = f"<!-- AUTO-GENERATED: {name} END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    replacement = f"{start}\n{content}\n{end}"
    updated, count = pattern.subn(lambda _: replacement, text, count=1)
    if count != 1:
        raise RuntimeError(f"Could not find exactly one marker pair for {name}")
    return updated

def main() -> None:
    text = README.read_text(encoding="utf-8")
    text = replace_block(text, "IMAGES", image_section())
    text = replace_block(text, "DEMONSTRATIONS", video_section())
    README.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
