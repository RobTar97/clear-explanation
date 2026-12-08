"""Render the two documentation GIFs with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 760, 300
PAPER = "#fcf3e5"
INK = "#172752"
MUTED = "#555068"
BLUE = "#2949a0"
PALE = "#e3eafb"
CORAL = "#f39781"
WHITE = "#fffaf1"
OUTLINE = "#cfc7b9"

TITLE = ImageFont.load_default(size=31)
LABEL = ImageFont.load_default(size=24)
DETAIL = ImageFont.load_default(size=19)
NUMBER = ImageFont.load_default(size=26)
FOLDER = Path(__file__).resolve().parents[1] / "docs" / "images"


def canvas(title):
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    draw.text((36, 25), title, font=TITLE, fill=INK)
    draw.line((36, 69, WIDTH - 36, 69), fill=OUTLINE, width=2)
    return image, draw


def quantum_frame(revealed, compare=False):
    image, draw = canvas("Quantum entanglement")
    results = (0, 1, 1, 0, 1, 0)

    draw.text((36, 82), "Same test on each pair", font=DETAIL, fill=MUTED)
    for name, y in (("Alice", 164), ("Bob", 218)):
        draw.text((36, y), name, font=LABEL, fill=INK, anchor="lm")

    for index, result in enumerate(results):
        x = 192 + index * 99
        draw.text((x, 120), str(index + 1), font=DETAIL, fill=MUTED, anchor="mm")
        if compare:
            draw.rounded_rectangle(
                (x - 40, 137, x + 40, 246), radius=13, fill=PALE, outline=BLUE, width=2
            )

        for y in (164, 218):
            if index < revealed:
                fill, text_color = (BLUE, WHITE) if result == 0 else (CORAL, INK)
                draw.rounded_rectangle((x - 23, y - 18, x + 23, y + 18), radius=7, fill=fill)
                draw.text((x, y), str(result), font=NUMBER, fill=text_color, anchor="mm")
            else:
                draw.ellipse((x - 3, y - 3, x + 3, y + 3), fill=OUTLINE)

    footer = "Compare records: each pair matches." if compare else "Each lab records its own results."
    draw.text((36, 267), footer, font=DETAIL, fill=INK)
    return image


def logo_card(draw, x, owner, version):
    draw.rounded_rectangle((x, 104, x + 225, 239), radius=15, fill=WHITE, outline=OUTLINE, width=2)
    draw.text((x + 18, 120), owner, font=LABEL, fill=INK)
    logo_x, logo_y = x + 32, 194
    if version == "A":
        draw.rounded_rectangle(
            (logo_x - 14, logo_y - 14, logo_x + 14, logo_y + 14), radius=4, fill=BLUE
        )
    else:
        draw.polygon(
            [(logo_x, logo_y - 16), (logo_x + 16, logo_y), (logo_x, logo_y + 16), (logo_x - 16, logo_y)],
            fill=CORAL,
        )
    draw.text((x + 59, logo_y), f"Logo {version}", font=LABEL, fill=INK, anchor="lm")


def cache_frame(time_label, site, browser, explanation, received):
    image, draw = canvas("Why the old logo appears")
    draw.text((36, 78), time_label, font=DETAIL, fill=MUTED)
    logo_card(draw, 36, "Website", site)
    logo_card(draw, WIDTH - 261, "Browser", browser)

    if received:
        draw.line((281, 173, 472, 173), fill=BLUE, width=3)
        draw.polygon([(472, 173), (460, 166), (460, 180)], fill=BLUE)
    else:
        draw.text((380, 173), "Saved copy", font=DETAIL, fill=INK, anchor="mm")

    draw.text((36, 267), explanation, font=DETAIL, fill=INK)
    return image


def save_gif(filename, frames, timing):
    # Omit the GIF loop extension so the final frame stays visible.
    frames[0].save(FOLDER / filename, save_all=True, append_images=frames[1:], duration=timing)


if __name__ == "__main__":
    save_gif(
        "entanglement.gif",
        [quantum_frame(count) for count in range(7)] + [quantum_frame(6, compare=True)],
        [800, 290, 290, 290, 290, 290, 460, 1900],
    )
    save_gif(
        "browser-cache.gif",
        [
            cache_frame("12:00", "A", "A", "The browser can reuse logo A for 30 minutes.", received=True),
            cache_frame("12:10", "B", "A", "The website changes. The browser uses the saved copy.", received=False),
            cache_frame("12:31", "B", "B", "The browser checks the website and gets logo B.", received=True),
        ],
        [1450, 1750, 1700],
    )
