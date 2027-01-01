"""Check the organization profile against the assets in this checkout."""
from html.parser import HTMLParser
from pathlib import Path

ASSETS = "https://raw.githubusercontent.com/LuminaMinecraft/.github/main/assets/"


class Profile(HTMLParser):
    images = 0

    def handle_starttag(self, tag, attrs):
        if tag not in ("img", "source"):
            return
        attrs = dict(attrs)
        if tag == "img":
            if not attrs.get("alt", "").strip():
                raise ValueError(f"Missing alt text at {self.getpos()}")
            self.images += 1
        url = attrs["src" if tag == "img" else "srcset"]
        if not url.startswith(ASSETS):
            raise ValueError(f"Expected a Lumina asset at {self.getpos()}: {url}")
        path = Path("assets") / url[len(ASSETS):]
        signature = {".png": b"\x89PNG\r\n\x1a\n", ".gif": b"GIF8"}[path.suffix]
        if not path.read_bytes().startswith(signature):
            raise ValueError(f"Invalid image header in {path}")


profile = Profile()
profile.feed(Path("profile/README.md").read_text(encoding="utf-8"))
profile.close()
if not profile.images:
    raise ValueError("No profile images found")
print(f"Checked {profile.images} images and their alternative sources.")
