PHONE_LENGTH = 11
PHONE_WITH_CODE_LENGTH = 12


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