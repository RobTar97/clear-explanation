"""Render the documentation GIFs with Pillow."""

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
SUNLIGHT = "#efbd52"
ORANGE = "#b94e31"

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


def sky_frame(stage):
    image, draw = canvas("Why the sky changes color")

    for x, label in ((36, "Daytime"), (394, "Sunset")):
        draw.rounded_rectangle((x, 83, x + 330, 251), radius=12, fill=WHITE, outline=OUTLINE, width=2)
        draw.rectangle((x + 12, 141, x + 318, 220), fill=PALE)
        draw.text((x + 15, 92), label, font=LABEL, fill=INK)

    day_sun, day_scatter, day_observer = (185, 119), (185, 170), (306, 215)
    low_sun, low_observer = (438, 131), (664, 215)
    draw.line((day_sun, (185, 220)), fill=SUNLIGHT, width=5)
    draw.line((low_sun, low_observer), fill=ORANGE if stage == 2 else SUNLIGHT, width=5)

    if stage >= 1:
        for tip in ((139, 193), (218, 146), day_observer):
            draw.line((day_scatter, tip), fill=BLUE, width=3)
    if stage == 2:
        for point, tip in (((479, 146), (472, 181)), ((528, 165), (550, 147)), ((582, 185), (571, 213))):
            draw.line((point, tip), fill=BLUE, width=3)

    for x, y in (day_sun, low_sun):
        draw.ellipse((x - 10, y - 10, x + 10, y + 10), fill=SUNLIGHT, outline=ORANGE)
    for x, y in (day_observer, low_observer):
        draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=INK)
        draw.text((x, 232), "You", font=DETAIL, fill=INK, anchor="mt")

    draw.text((51, 227), "Shorter path", font=DETAIL, fill=MUTED)
    draw.text((409, 227), "Longer path", font=DETAIL, fill=MUTED)
    explanations = (
        "The low Sun's light passes through more air.",
        "Blue light scatters. Some of it reaches you from the sky.",
        "More blue scatters away. Light from the low Sun looks warmer.",
    )
    draw.text((36, 269), explanations[stage], font=DETAIL, fill=INK)
    return image


def averages_frame(stage):
    image, draw = canvas("Which average counts every student?")
    for x, label in ((36, "Class"), (170, "Students"), (325, "Average"), (480, "Total points")):
        draw.text((x, 94), label, font=DETAIL, fill=MUTED)

    for y, name, students, average in ((141, "A", 2, 60), (191, "B", 6, 100)):
        draw.rounded_rectangle((36, y - 15, 724, y + 24), radius=7, fill=WHITE)
        draw.text((52, y - 9), name, font=LABEL, fill=INK)
        draw.text((170, y - 9), str(students), font=LABEL, fill=INK)
        draw.text((325, y - 9), str(average), font=LABEL, fill=INK)
        if stage >= 1:
            draw.text((480, y - 9), f"{students} x {average} = {students * average}", font=LABEL, fill=BLUE)

    explanation = (
        "Average the two class averages: (60 + 100) / 2 = 80",
        "Find how many points each class earned.",
        "Average all eight students: (120 + 600) / 8 = 90",
    )[stage]
    draw.line((36, 230, 724, 230), fill=OUTLINE, width=2)
    if stage == 2:
        draw.text((36, 236), "Average of class averages: 80", font=DETAIL, fill=MUTED)
    draw.text((36, 259), explanation, font=LABEL, fill=BLUE if stage == 2 else INK)
    return image


def dns_frame(stage):
    image, draw = canvas("Follow a DNS lookup")
    draw.text((36, 84), "No saved address for example.com", font=DETAIL, fill=MUTED)
    for x, y, label in ((36, 116, "Browser"), (280, 116, "Resolver"), (524, 116, "DNS servers"), (524, 198, "Web server")):
        draw.rounded_rectangle((x, y, x + 200, y + 46), radius=9, fill=WHITE, outline=OUTLINE, width=2)
        draw.text((x + 100, y + 23), label, font=LABEL, fill=INK, anchor="mm")

    if stage in (0, 1):
        direction = 1 if stage == 0 else -1
        for left, right in ((243, 273), (487, 517)):
            start, end = (left, right) if direction == 1 else (right, left)
            draw.line((start, 139, end, 139), fill=BLUE, width=3)
            draw.polygon([(end, 139), (end - 8 * direction, 133), (end - 8 * direction, 145)], fill=BLUE)
    else:
        draw.line([(136, 167), (136, 221), (516, 221)], fill=BLUE, width=3)
        draw.polygon([(516, 221), (507, 215), (507, 227)], fill=BLUE)
        draw.text((326, 213), "Request the page", font=DETAIL, fill=INK, anchor="ms")

    explanations = (
        "Look up the address for example.com.",
        "Return the IP address to the browser.",
        "Use that address to ask for the page.",
    )
    draw.text((36, 269), explanations[stage], font=DETAIL, fill=INK)
    return image


def tense_frame(stage):
    image, draw = canvas("Five years in Tokyo")
    now = 676
    draw.text((now, 84), "Now", font=DETAIL, fill=MUTED, anchor="mt")
    draw.line((now, 110, now, 241), fill=OUTLINE, width=2)

    for row, (y, verb, start, end, color) in enumerate((
        (110, "I've lived", 488, now, BLUE),
        (189, "I lived", 365, 553, ORANGE),
    )):
        if stage > row:
            draw.rounded_rectangle((36, y - 1, 147, y + 28), radius=6, fill=PALE if row == 0 else CORAL)
        draw.text((44, y), verb, font=LABEL, fill=INK)
        draw.text((156, y), "in Tokyo for five years.", font=LABEL, fill=INK)
        line_y = y + 42
        draw.line((44, line_y, 710, line_y), fill=OUTLINE, width=2)
        if stage > row:
            draw.line((start, line_y, end, line_y), fill=color, width=5)
            for point in (start, end):
                draw.ellipse((point - 4, line_y - 4, point + 4, line_y + 4), fill=color)
            draw.text(((start + end) // 2, line_y + 8), "5 years", font=DETAIL, fill=INK, anchor="mt")

    explanations = (
        "Compare the verb forms.",
        "I've lived: the five years lead up to now.",
        "I lived: the five-year period ended before now.",
    )
    draw.text((36, 269), explanations[stage], font=DETAIL, fill=INK)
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
    for filename, render in (
        ("sky-colors.gif", sky_frame),
        ("class-averages.gif", averages_frame),
        ("dns-lookup.gif", dns_frame),
        ("tokyo-tense.gif", tense_frame),
    ):
        save_gif(filename, [render(stage) for stage in range(3)], [1300, 1600, 2000])
