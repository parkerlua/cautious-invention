"""Message text and buttons. Edit wording here."""
import re

from config import CONTACT_USERNAME, TOS_URL, VOUCH_URL

OWNER = f"@{CONTACT_USERNAME}"

def paragraph(text: str | list) -> dict:
    return {"type": "paragraph", "text": text}


def button_row(text: str, style: str | None = None, **action) -> dict:
    button = {"text": text, **action}
    if style is not None:
        button["style"] = style
    return {"type": "buttons", "buttons": [button]}


def start_blocks(warning_emoji: str | dict, contact_emoji: str | dict) -> list[dict]:
    return [
        paragraph([warning_emoji, " ", {"type": "bold", "text": "BEWARE OF IMPERSONATORS!"}]),
        paragraph([contact_emoji, f" MY ONLY CONTACT\n{OWNER}"]),
        paragraph("Scammers frequently add you to a fabricated MM group chat via a counterfeit "
                  "Telegram account after the group is established."),
        paragraph("The impersonator’s account will never share the same username. Instead, it "
                  "will appear in their bio or location."),
        button_row("Terms of Service", url=TOS_URL),
    ]


ONSITE_BLOCKS = [
    {"type": "photo", "photo": {"type": "photo", "media": "attach://onsite_photo"}},
    paragraph([{"type": "bold", "text": "How to verify it’s me on-site"}]),
    paragraph("Open my OGU profile and tap the Telegram button in my signature, as shown above."),
    paragraph("Message me through that link. I’ll send you the Telegram group link "
              "so you can confirm we’re in the same deal chat."),
    button_row("OGUsers", "primary", url="https://oguser.com/how"),
]

MML_TEXT = (
    "Please state all of the following\n\n"
    "1. The deal (username, platform)\n"
    "2. The USD amount of the deal\n"
    "3. Which crypto is being used\n"
    "4. Who is the buyer and seller\n\n"
    "Fee: 1% of the deal, minimum fee $1"
)

# Matches "$150", "$ 1,200.50", "150$", "150 USD", "150usd"
_AMOUNT_RE = re.compile(
    r"\$\s*(\d[\d,]*(?:\.\d+)?)"
    r"|(\d[\d,]*(?:\.\d+)?)\s*(?:\$|usd\b)",
    re.IGNORECASE,
)


def amount_from_title(title: str | None) -> str | None:
    """Pull the deal amount out of a group title, e.g. 'MM | $150' -> '150'."""
    if not title:
        return None
    m = _AMOUNT_RE.search(title)
    if not m:
        return None
    return (m.group(1) or m.group(2)).rstrip(".")


def vouch_line(amount: str) -> str:
    return f"Vouch {OWNER} ${amount} MM/Proxy"


def vouch_blocks(amount: str) -> list[dict]:
    return [
        paragraph("Thanks for using @Floral Middleman/Proxy Service!"),
        paragraph("OGU: oguser.com/how vouch & rep"),
        paragraph("This chat will be disabled & archived in 60 minutes."),
        button_row("Click here to vouch", "success", url=VOUCH_URL),
        button_row("Copy Message", copy_text={"text": vouch_line(amount)}),
    ]
