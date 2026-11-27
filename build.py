import sys
import zipfile
from pathlib import Path

from PIL import Image

SIZE = (1264, 1680)


def grey(png, out):
    image = Image.open(png)
    if image.size != SIZE:
        sys.exit(f"{png}: {image.width}x{image.height}, want {SIZE[0]}x{SIZE[1]}")
    white = Image.new("RGBA", SIZE, "white")
    out.write_bytes(
        Image.alpha_composite(white, image.convert("RGBA")).convert("L").tobytes()
    )


def bootanimation(src, out):
    with zipfile.ZipFile(out, "w") as z:
        for path in [src / "desc.txt", *sorted(src.rglob("*.png"))]:
            info = zipfile.ZipInfo(
                path.relative_to(src).as_posix(), (1980, 1, 1, 0, 0, 0)
            )
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes())


src, out = map(Path, sys.argv[1:])
grey(src / "sleep.png", out / "eink_sleep.gray")
grey(src / "poweroff.png", out / "eink_poweroff.gray")
bootanimation(src / "bootanimation", out / "bootanimation-onyx.zip")
