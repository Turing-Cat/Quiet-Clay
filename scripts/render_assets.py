from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = ROOT / "icons"
STORE_DIR = ROOT / "store" / "assets"

OCHRE = "#D97757"
INACTIVE = "#B0AEA5"
CREAM = "#FAF9F5"
PAPER = "#F0EEE6"
TERRACOTTA = "#141413"
GOLD = "#F5E3C7"
SCALE = 4


def new_canvas(width: int, height: int, color: str) -> Image.Image:
    return Image.new("RGB", (width * SCALE, height * SCALE), color)


def box(values: tuple[float, float, float, float]) -> tuple[int, int, int, int]:
    return tuple(round(value * SCALE) for value in values)


def cubic_curve(
    start: tuple[float, float],
    control_a: tuple[float, float],
    control_b: tuple[float, float],
    end: tuple[float, float],
    steps: int = 48,
) -> list[tuple[int, int]]:
    points = []
    for index in range(steps + 1):
        t = index / steps
        inverse = 1 - t
        x = (
            inverse**3 * start[0]
            + 3 * inverse**2 * t * control_a[0]
            + 3 * inverse * t**2 * control_b[0]
            + t**3 * end[0]
        )
        y = (
            inverse**3 * start[1]
            + 3 * inverse**2 * t * control_a[1]
            + 3 * inverse * t**2 * control_b[1]
            + t**3 * end[1]
        )
        points.append((round(x * SCALE), round(y * SCALE)))
    return points


def draw_mark(draw: ImageDraw.ImageDraw, cx: float, cy: float, radius: float) -> None:
    draw.ellipse(box((cx - radius, cy - radius, cx + radius, cy + radius)), fill=OCHRE)

    bar_width = radius / 3
    bottom = cy + radius * 0.56
    for offset, top in (
        (-radius * 0.35, cy - radius * 0.08),
        (0, cy - radius * 0.29),
        (radius * 0.35, cy - radius * 0.08),
    ):
        draw.rounded_rectangle(
            box(
                (
                    cx + offset - bar_width / 2,
                    top,
                    cx + offset + bar_width / 2,
                    bottom,
                )
            ),
            radius=round(bar_width * SCALE / 2),
            fill=CREAM,
        )

    dot_radius = radius * 0.145
    dot_x = cx + radius * 0.58
    dot_y = cy - radius * 0.58
    draw.ellipse(
        box(
            (
                dot_x - dot_radius,
                dot_y - dot_radius,
                dot_x + dot_radius,
                dot_y + dot_radius,
            )
        ),
        fill=TERRACOTTA,
    )


def save(image: Image.Image, destination: Path, size: tuple[int, int]) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    image.resize(size, Image.Resampling.LANCZOS).save(destination, optimize=True)


def render_icon(size: int) -> None:
    image = Image.new("RGBA", (128 * SCALE, 128 * SCALE), (0, 0, 0, 0))
    draw_mark(ImageDraw.Draw(image), 64, 64, 48)
    save(image, ICONS_DIR / f"icon-{size}.png", (size, size))


def render_small_promo() -> None:
    image = new_canvas(440, 280, PAPER)
    draw = ImageDraw.Draw(image)
    curve = cubic_curve((0, 202), (86, 169), (142, 183), (215, 219))
    curve += cubic_curve((215, 219), (288, 255), (354, 256), (440, 214))[1:]
    draw.polygon(
        curve
        + [
            (440 * SCALE, 280 * SCALE),
            (0, 280 * SCALE),
        ],
        fill=CREAM,
    )
    draw_mark(draw, 220, 132, 81)
    draw.ellipse(box((63, 62, 83, 82)), fill=GOLD)
    draw.ellipse(box((349, 181, 381, 213)), fill=INACTIVE)
    save(image, STORE_DIR / "promo-small-440x280.png", (440, 280))


def render_marquee() -> None:
    image = new_canvas(1400, 560, PAPER)
    draw = ImageDraw.Draw(image)
    curve = cubic_curve((0, 405), (218, 330), (397, 348), (594, 435))
    curve += cubic_curve((594, 435), (791, 522), (1008, 531), (1400, 372))[1:]
    draw.polygon(
        curve
        + [
            (1400 * SCALE, 560 * SCALE),
            (0, 560 * SCALE),
        ],
        fill=CREAM,
    )
    draw_mark(draw, 700, 262, 168)
    draw.ellipse(box((171, 130, 239, 198)), fill=GOLD)
    draw.ellipse(box((1138, 306, 1242, 410)), fill=INACTIVE)
    draw.ellipse(box((1077, 117, 1103, 143)), fill=OCHRE)
    draw.ellipse(box((309, 386, 345, 422)), fill="#C6613F")
    save(image, STORE_DIR / "promo-marquee-1400x560.png", (1400, 560))


for icon_size in (16, 32, 48, 128):
    render_icon(icon_size)

render_small_promo()
render_marquee()
print("Rendered theme icons and Chrome Web Store promotional images.")
