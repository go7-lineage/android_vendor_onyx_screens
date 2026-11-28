import shutil
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = (1264, 1680)


def flatten(png):
    image = Image.open(png)
    if image.size != SIZE:
        sys.exit(f"{png}: {image.width}x{image.height}, want {SIZE[0]}x{SIZE[1]}")
    white = Image.new("RGBA", SIZE, "white")
    return Image.alpha_composite(white, image.convert("RGBA")).convert("L")


def grey(png, out):
    out.write_bytes(flatten(png).tobytes())


def font(ttf, out):
    face = ImageFont.truetype(ttf, 96)
    w = round(face.getlength("0"))
    h = sum(face.getmetrics())
    image = Image.new("L", (96 * w, 2 * h))
    draw = ImageDraw.Draw(image)
    for row in range(2):
        for i in range(95):
            draw.text((i * w, row * h), chr(0x20 + i), fill=255, font=face)
    image.save(out)


def bootanimation(src, out):
    with zipfile.ZipFile(out, "w") as z:
        for path in [src / "desc.txt", *sorted(src.rglob("*.png"))]:
            info = zipfile.ZipInfo(
                path.relative_to(src).as_posix(), (1980, 1, 1, 0, 0, 0)
            )
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes())


src, out, ttf = map(Path, sys.argv[1:])
grey(src / "sleep.png", out / "eink_sleep.gray")
grey(src / "poweroff.png", out / "eink_poweroff.gray")
flatten(src / "charging.png").save(out / "charging.png")
font(ttf, out / "charging_font.png")
shutil.copy(src / "charging.txt", out / "charging.txt")
bootanimation(src / "bootanimation", out / "bootanimation-onyx.zip")
