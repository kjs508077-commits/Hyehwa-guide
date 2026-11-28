#!/usr/bin/env python3
"""숙소용 QR 코드 생성 — 배포된 가이드 URL을 담는다.

사용: python3 make_qr.py "https://kjs508077-commits.github.io/Hyehwa-guide/" [출력경로]
기본 출력: downloads/hyehwa-guide-qr.png
"""
import pathlib
import sys

import qrcode
from PIL import Image, ImageDraw, ImageFont
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import SolidFillColorMask
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer

URL = sys.argv[1] if len(sys.argv) > 1 else "https://kjs508077-commits.github.io/Hyehwa-guide/"
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "downloads/hyehwa-guide-qr.png")

qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_Q,  # 25% 복원 — 인쇄/스티커 여유
    box_size=24,
    border=4,
)
qr.add_data(URL)
qr.make(fit=True)
img = qr.make_image(
    image_factory=StyledPilImage,
    module_drawer=RoundedModuleDrawer(),
    color_mask=SolidFillColorMask(back_color=(255, 255, 255), front_color=(31, 61, 46)),
).convert("RGB")

# 아래에 안내 문구를 붙인다 (스캔 영역은 건드리지 않음)
w, h = img.size
pad = 60
canvas = Image.new("RGB", (w, h + pad + 90), (255, 255, 255))
canvas.paste(img, (0, 0))
draw = ImageDraw.Draw(canvas)
font = None
for path in ("/workspace/fonts/youon/NotoSansKR-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
    try:
        font = ImageFont.truetype(path, 44)
        break
    except Exception:  # noqa: BLE001
        continue
if font is None:
    font = ImageFont.load_default()
text = "혜화문명동 · 게스트 가이드"
tw = draw.textlength(text, font=font)
draw.text(((w - tw) / 2, h + 34), text, fill=(31, 61, 46), font=font)

OUT.parent.mkdir(parents=True, exist_ok=True)
canvas.save(OUT, "PNG", optimize=True)
print(f"saved {OUT} ({canvas.size[0]}x{canvas.size[1]}) for {URL}")
