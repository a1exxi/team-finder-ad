import random
from io import BytesIO

from django.core.files.uploadedfile import InMemoryUploadedFile
from PIL import Image, ImageDraw, ImageFont

PHONE_LENGTH = 11
PHONE_WITH_CODE_LENGTH = 12

FONT_PATH = "static/fonts/Neue_Haas_Grotesk_Display_Pro_75_Bold.otf"
AVATAR_SIZE = (200, 200)
FONT_COLOR = (255, 255, 255)

AVATAR_COLORS = [
    (74, 144, 217),
    (80, 200, 120),
    (147, 112, 219),
    (230, 126, 34),
    (46, 204, 113),
    (231, 76, 60),
    (52, 152, 219),
    (155, 89, 182),
    (26, 188, 156),
    (243, 156, 18),
    (41, 128, 185),
    (39, 174, 96),
    (142, 68, 173),
    (211, 84, 0),
    (22, 160, 133),
    (230, 147, 160),
    (120, 180, 200),
    (200, 150, 120),
]


def generate_avatar_image(name: str) -> InMemoryUploadedFile:
    letter = name[0].upper() if name else "?"
    bg_color = random.choice(AVATAR_COLORS)
    img = Image.new("RGB", AVATAR_SIZE, bg_color)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT_PATH, 72)
    bbox = draw.textbbox((0, 0), letter, font=font, font_size=60)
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