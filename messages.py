"""Message text and buttons. Edit wording here."""
import re

from telegram import CopyTextButton, InlineKeyboardButton, InlineKeyboardMarkup

from config import OWNER_USERNAME, TOS_URL, VOUCH_URL

OWNER = f"@{OWNER_USERNAME}"

def start_text(warning_emoji: str, contact_emoji: str) -> str:
    return (
        f"{warning_emoji} <b>BEWARE OF IMPERSONATORS!</b>\n\n"
        f"{contact_emoji} MY ONLY CONTACT\n"
        f"{OWNER}\n\n"
        "Scammers frequently add you to a fabricated MM group chat via a counterfeit "
        "Telegram account after the group is established.\n\n"
        "The impersonator’s account will never share the same username. Instead, it "
        "will appear in their bio or location."
    )

START_BUTTONS = InlineKeyboardMarkup([[
    InlineKeyboardButton("Terms of Service", url=TOS_URL, style="primary"),
]])

ONSITE_TEXT = (
    "<b>How to verify it’s me on-site</b>\n\n"
    "Open my OGU profile and tap the Telegram button.\n\n"
    "Message me through that link. I’ll send you the Telegram group link "
    "so you can confirm we’re in the same deal chat."
)

ONSITE_BUTTONS = InlineKeyboardMarkup([[
    InlineKeyboardButton("OGUsers", url="https://oguser.com/how", style="primary"),
]])

MML_TEXT = (
    "Please state all of the following\n\n"
    "1. The deal (username, platform)\n"
    "2. The USD amount of the deal\n"
    "3. Which crypto is being used\n"
    "4. Who is the buyer and seller\n\n"
    "Fee: 1% of the deal, minimum fee $1"
)

VOUCH_TEXT = (
    "Thanks for using @Floral Middleman/Proxy Service!\n\n"
    "OGU: oguser.com/how vouch &amp; rep\n\n"
    "This chat will be disabled &amp; archived in 60 minutes."
)

# Matches "$150", "$ 1,200.50", "150$", "150 USD", "150usd"
_AMOUNT_RE = re.compile(
    r"\$\s*(\d[\d,]*(?:\.\d+)?)"
    r"|(\d[\d,]*(?:\.\d+)?)\s*(?:\$|usd\b)",
    re.IGNORECASE,
)


def amount_from_title(title: str | None) -> str | None:
    """Pull the deal amount out of a group title, e.g. 'MM | $150 | floral' -> '150'."""
    if not title:
        return None
    m = _AMOUNT_RE.search(title)
    if not m:
        return None
    return (m.group(1) or m.group(2)).rstrip(".")


def vouch_line(amount: str) -> str:
    return f"Vouch {OWNER} ${amount} MM/Proxy"


def vouch_buttons(amount: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Click here to vouch", url=VOUCH_URL, style="success")],
        [InlineKeyboardButton("Copy Message", copy_text=CopyTextButton(vouch_line(amount)))],
    ])
