from pathlib import Path
from urllib.parse import quote
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
MEDIA = ROOT / "media"
IMAGES = MEDIA / "images"
VIDEOS = MEDIA / "videos"
THUMBNAILS = ROOT / "assets" / "video-posters"
CUSTOM_THUMBNAILS = IMAGES / "video-thumbnails"
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
VIDEO_EXTS = {".mp4", ".webm", ".mov"}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def rel(path):
    return quote(path.relative_to(ROOT).as_posix(), safe="/")

def title(path):
    return path.stem.replace("-", " ").replace("_", " ").strip().title()

def make_video_thumbnail(video):
    CUSTOM_THUMBNAILS.mkdir(parents=True, exist_ok=True)
    custom_poster = CUSTOM_THUMBNAILS / (video.stem + ".jpg")
    if custom_poster.exists():
        return custom_poster
    THUMBNAILS.mkdir(parents=True, exist_ok=True)
    poster = THUMBNAILS / (video.stem + ".jpg")
    if poster.exists():
        return poster
    title_file = None
    try:
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(video)],
            check=True, capture_output=True, text=True
        )
        duration = max(0.0, float(probe.stdout.strip()))
        timestamp = min(2.0, max(0.0, duration * 0.12))
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", suffix=".txt", delete=False) as handle:
            handle.write(title(video))
            title_file = handle.name
        filters = (
            "scale=1280:720:force_original_aspect_ratio=increase,"
            "crop=1280:720,"
            "drawbox=x=0:y=470:w=iw:h=250:color=0x07111f@0.78:t=fill,"
            "drawbox=x=64:y=520:w=82:h=7:color=0x5eead4:t=fill,"
            "drawtext=fontfile=" + FONT + ":text='DECODEX  /  PRODUCT DEMONSTRATION':"
            "fontcolor=0x5eead4:fontsize=18:x=64:y=555,"
            "drawtext=fontfile=" + FONT + ":textfile=" + title_file + ":"
            "fontcolor=white:fontsize=42:x=64:y=590"
        )
        subprocess.run(
            ["ffmpeg", "-y", "-ss", str(timestamp), "-i", str(video),
             "-frames:v", "1", "-vf", filters, "-q:v", "2", str(poster)],
            check=True, capture_output=True
        )
        return poster if poster.exists() else None
    except (OSError, ValueError, subprocess.CalledProcessError):
        return None
    finally:
        if title_file:
            Path(title_file).unlink(missing_ok=True)

def image_gallery():
    files = sorted(
        p for p in IMAGES.rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
        and "video-thumbnails" not in p.parts
    )
    if not files:
        return "_Product screenshots will appear here as they are uploaded._"
    cells = []
    for p in files:
        cells.append(
            '<td width="50%" valign="top"><a href="' + rel(p) + '"><img src="' +
            rel(p) + '" alt="' + title(p) + '" width="100%"></a><p align="center"><sub>' +
            title(p) + '</sub></p></td>'
        )
    rows = []
    for i in range(0, len(cells), 2):
        rows.append("<tr>" + "".join(cells[i:i+2]) + "</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"

def video_gallery():
    videos = sorted(
        p for p in VIDEOS.rglob("*")
        if p.is_file() and p.suffix.lower() in VIDEO_EXTS
    )
    cards = []
    for p in videos:
        poster = make_video_thumbnail(p)
        if poster:
            cards.append(
                '<td width="50%" valign="top"><a href="' + rel(p) +
                '"><img src="' + rel(poster) + '" alt="Watch ' + title(p) +
                '" width="100%"></a><p align="center"><strong>' + title(p) +
                '</strong><br><sub>' + p.parent.name.replace("-", " ").title() +
                '</sub></p></td>'
            )
        else:
            cards.append('<td><p><a href="' + rel(p) + '">' + title(p) + '</a></p></td>')

    external = VIDEOS / "EXTERNAL_VIDEO_LINKS.md"
    if external.exists():
        content = external.read_text(encoding="utf-8")
        content = re.sub(r"```.*?```", "", content, flags=re.S)
        pattern = re.compile(
            r'- title:\s*(.+?)\n\s*type:\s*(.+?)\n\s*url:\s*(https?://\S+)\n\s*thumbnail:\s*(.+?)\n\s*description:\s*(.+?)(?=\n- title:|\Z)',
            re.S
        )
        for match in pattern.finditer(content):
            name, kind, url, thumb, description = [x.strip() for x in match.groups()]
            thumb_path = ROOT / thumb
            if thumb_path.exists():
                cards.append(
                    '<td width="50%" valign="top"><a href="' + url +
                    '"><img src="' + rel(thumb_path) + '" alt="Watch ' + name +
                    '" width="100%"></a><p align="center"><strong>' + name +
                    '</strong><br><sub>' + kind + '</sub><br>' + description +
                    '</p></td>'
                )
            else:
                cards.append('<td><p><a href="' + url + '">' + name +
                             '</a><br><sub>' + kind + '. Add a thumbnail at ' +
                             thumb + '.</sub></p></td>')

    if not cards:
        return "_Product demonstrations will appear here as videos are uploaded._"
    rows = []
    for i in range(0, len(cards), 2):
        rows.append("<tr>" + "".join(cards[i:i+2]) + "</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"

def replace_block(text, name, content):
    start = "<!-- AUTO-GENERATED: " + name + " START -->"
    end = "<!-- AUTO-GENERATED: " + name + " END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    updated, count = pattern.subn(lambda _: start + "\n" + content + "\n" + end, text, count=1)
    if count != 1:
        raise RuntimeError("Missing or duplicate README marker for " + name)
    return updated

def main():
    text = README.read_text(encoding="utf-8")
    text = replace_block(text, "IMAGES", image_gallery())
    text = replace_block(text, "DEMONSTRATIONS", video_gallery())
    README.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
