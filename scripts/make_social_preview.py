"""Generate the 1280x640 GitHub social preview image.

Reproducible with Pillow only; all values are headline results from the
executed analysis (see README / outputs/build_summary.json). Palette matches
the hero dashboard (navy/teal/amber/coral, no party colours).
"""
from __future__ import annotations

import pathlib

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "social-preview.png"

W, H = 1280, 640
NAVY = "#173A5E"
TEAL = "#0E7C7B"
AMBER = "#C07F1F"  # darker amber for text contrast on white
AMBER_LIGHT = "#E8A13A"
CORAL = "#C8503C"
SLATE = "#5B6B7A"
BG = "#FBFCFD"
TRACK = "#EAF0F4"
BORDER = "#D5DEE6"

FONT_DIR = pathlib.Path("/usr/share/fonts/truetype/dejavu")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


def rounded(draw: ImageDraw.ImageDraw, box, radius, **kw) -> None:
    draw.rounded_rectangle(box, radius=radius, **kw)


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Top accent stripe (teal / coral / amber)
    d.rectangle([0, 0, 560, 12], fill=TEAL)
    d.rectangle([560, 0, 960, 12], fill=CORAL)
    d.rectangle([960, 0, W, 12], fill=AMBER_LIGHT)

    x = 64
    d.text((x, 54), "IKLIM BISNIS INDONESIA  •  PYTHON + SQL + EXCEL",
           font=font(20, bold=True), fill=TEAL)
    d.text((x, 92), "Indonesia Business", font=font(56, bold=True), fill=NAVY)
    d.text((x, 158), "Climate Monitor", font=font(56, bold=True), fill=NAVY)
    d.text((x, 240), "Oktober 2024 – Desember 2026", font=font(30, bold=True), fill=NAVY)
    d.text((x, 284), "20 indikator resmi  •  5 pilar  •  indeks komposit",
           font=font(23), fill=SLATE)

    # Right panel: pillar scores as diverging mini-bars (0 = baseline Okt 2024)
    px0, py0, px1, py1 = 712, 52, 1216, 336
    rounded(d, [px0, py0, px1, py1], 18, fill="white", outline=BORDER, width=2)
    d.text((px0 + 26, py0 + 18), "Skor per pilar", font=font(25, bold=True), fill=NAVY)
    d.text((px0 + 26, py0 + 50), "0 = baseline Okt 2024", font=font(20), fill=SLATE)

    pillars = [
        ("Pertumbuhan", 1.11),
        ("Investasi", 0.66),
        ("Fiskal", 0.28),
        ("Konsumen & kerja", -0.07),
        ("Pembiayaan & eksternal", -0.94),
    ]
    label_w = 238
    bar_x0 = px0 + 26 + label_w
    bar_x1 = px1 - 88
    zero_x = bar_x0 + (bar_x1 - bar_x0) / 2
    scale = (bar_x1 - bar_x0) / 2 / 1.25  # ±1.25 points fills half the track
    y = py0 + 92
    for name, score in pillars:
        colour = TEAL if score >= 0 else CORAL
        name_size = 19
        while d.textlength(name, font=font(name_size, bold=True)) > label_w - 10 and name_size > 14:
            name_size -= 1
        d.text((px0 + 26, y + 2), name, font=font(name_size, bold=True), fill=NAVY)
        rounded(d, [bar_x0, y + 3, bar_x1, y + 23], 10, fill=TRACK)
        end_x = zero_x + score * scale
        rounded(d, [min(zero_x, end_x), y + 3, max(zero_x, end_x), y + 23], 10, fill=colour)
        label = f"{score:+.2f}".replace(".", ",").replace("-", "−")
        d.text((bar_x1 + 12, y), label, font=font(21, bold=True), fill=colour)
        y += 40
    d.line([zero_x, py0 + 88, zero_x, y - 14], fill=NAVY, width=3)

    # KPI cards
    cards = [
        ("101,2", "Indeks Iklim Bisnis", "baseline Okt 2024 = 100", TEAL),
        ("5,47%", "Pertumbuhan PDB", "TW III 2026 (yoy)", NAVY),
        ("54,8", "PMI Manufaktur", "Nov 2026, tertinggi 5 tahun", TEAL),
        ("Rp18.415", "Rupiah per USD", "15 Des 2026", CORAL),
    ]
    cy0, cy1 = 384, 540
    gap = 24
    cw = (W - 2 * x - 3 * gap) // 4
    for i, (value, label, sub, colour) in enumerate(cards):
        cx0 = x + i * (cw + gap)
        cx1 = cx0 + cw
        rounded(d, [cx0, cy0, cx1, cy1], 18, fill="white", outline=colour, width=3)
        size = 44
        while d.textlength(value, font=font(size, bold=True)) > cw - 48 and size > 24:
            size -= 2
        d.text((cx0 + 24, cy0 + 24), value, font=font(size, bold=True), fill=colour)
        label_size = 22
        while d.textlength(label, font=font(label_size, bold=True)) > cw - 48 and label_size > 16:
            label_size -= 1
        d.text((cx0 + 24, cy0 + 88), label, font=font(label_size, bold=True), fill=NAVY)
        sub_size = 20
        while d.textlength(sub, font=font(sub_size)) > cw - 48 and sub_size > 14:
            sub_size -= 1
        d.text((cx0 + 24, cy0 + 118), sub, font=font(sub_size), fill=SLATE)

    # Footer
    d.text((x, 574), "Ralphi Adam Subekti", font=font(24, bold=True), fill=NAVY)
    note = "Pertumbuhan & investasi menguat, rupiah & daya beli menekan"
    nw = d.textlength(note, font=font(22))
    d.text((W - x - nw, 576), note, font=font(22), fill=SLATE)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG")
    print(f"Saved {OUT} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
