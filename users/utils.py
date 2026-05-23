import random
from io import BytesIO

from django.core.files.uploadedfile import InMemoryUploadedFile
from PIL import Image, ImageDraw, ImageFont

PHONE_LENGTH = 11
PHONE_WITH_CODE_LENGTH = 12

FONT_PATH = "static/fonts/Neue_Haas_Grotesk_Display_Pro_75_Bold.otf"
AVATAR_SIZE = (200, 200)
FONT_COLOR = (255, 255, 255)

COLOR_BLUE = (74, 144, 217)
COLOR_GREEN = (80, 200, 120)
COLOR_PURPLE = (147, 112, 219)
COLOR_ORANGE = (230, 126, 34)
COLOR_LIGHT_GREEN = (46, 204, 113)
COLOR_RED = (231, 76, 60)
COLOR_SKY_BLUE = (52, 152, 219)
COLOR_VIOLET = (155, 89, 182)
COLOR_TEAL = (26, 188, 156)
COLOR_YELLOW = (243, 156, 18)
COLOR_DARK_BLUE = (41, 128, 185)
COLOR_MEDIUM_GREEN = (39, 174, 96)
COLOR_DARK_PURPLE = (142, 68, 173)
COLOR_BURNT_ORANGE = (211, 84, 0)
COLOR_MEDIUM_TEAL = (22, 160, 133)
COLOR_PINK = (230, 147, 160)
COLOR_LIGHT_BLUE = (120, 180, 200)
COLOR_BROWN = (200, 150, 120)

AVATAR_COLORS = [
    COLOR_BLUE,
    COLOR_GREEN,
    COLOR_PURPLE,
    COLOR_ORANGE,
    COLOR_LIGHT_GREEN,
    COLOR_RED,
    COLOR_SKY_BLUE,
    COLOR_VIOLET,
    COLOR_TEAL,
    COLOR_YELLOW,
    COLOR_DARK_BLUE,
    COLOR_MEDIUM_GREEN,
    COLOR_DARK_PURPLE,
    COLOR_BURNT_ORANGE,
    COLOR_MEDIUM_TEAL,
    COLOR_PINK,
    COLOR_LIGHT_BLUE,
    COLOR_BROWN,
]


def generate_avatar_image(name: str) -> InMemoryUploadedFile:
    letter = name[0].upper() if name else "?"
    bg_color = random.choice(AVATAR_COLORS)
    img = Image.new("RGB", AVATAR_SIZE, bg_color)
    draw = ImageDraw.Draw(img)

    font_size = int(AVATAR_SIZE[0] * 0.4)
    try:
        font = ImageFont.truetype(FONT_PATH, font_size)
    except OSError:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), letter, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    x = (AVATAR_SIZE[0] - text_w) / 2 - bbox[0]
    y = (AVATAR_SIZE[1] - text_h) / 2 - bbox[1]

    draw.text((x, y), letter, fill=FONT_COLOR, font=font)

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)
    return InMemoryUploadedFile(
        buffer,
        None,
        f"avatar_{name}.png",
        "image/png",
        buffer.getbuffer().nbytes,
        None,
    )


def normalize_phone(phone: str) -> str:
    phone = phone.strip().replace(" ", "").replace("-", "")

    if phone.startswith("8") and len(phone) == PHONE_LENGTH:
        phone = "+7" + phone[1:]

    if not (
        phone.startswith("+7")
        and len(phone) == PHONE_WITH_CODE_LENGTH
        and phone[2:].isdigit()
    ):
        raise ValueError("Телефон должен быть в формате 8XXXXXXXXXX или +7XXXXXXXXXX")

    return phone


def validate_github_url(url: str) -> str:
    if url and "github.com" not in url:
        raise ValueError("Ссылка должна вести на GitHub")
    return url
