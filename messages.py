"""Message text and buttons. Edit wording here."""
import re
from html import escape

from telegram import CopyTextButton, InlineKeyboardButton, InlineKeyboardMarkup

from config import OWNER_USERNAME, TOS_URL, VOUCH_URL

OWNER = f"@{OWNER_USERNAME}"

START_TEXT = (
    "<b>⚡️ BEWARE OF IMPERSONATORS!</b>\n\n"
    "MY ONLY CONTACT\n"
    f"{OWNER}\n\n"
    "Scammers frequently add you to a fabricated MM group chat via a counterfeit "
    "Telegram account after the group is established.\n\n"
    "The impersonator’s account will never share the same username. Instead, it "
    "will appear in their bio or location."
)

START_BUTTONS = InlineKeyboardMarkup([[
    InlineKeyboardButton("Terms of Service", url=TOS_URL),  # no style = grey
]])

VOUCH_TEXT = (
    "Thanks for using @Late Middleman/Proxy Service!\n\n"
    "OGU: oguser.com/how vouch &amp; rep\n\n"
    "This chat will be disabled &amp; archived in 60 minutes."
)

VOUCH_BUTTONS = InlineKeyboardMarkup([[
    InlineKeyboardButton("Click here to vouch", url=VOUCH_URL, style="success"),  # green
]])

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


def vouch_copy(amount: str) -> tuple[str, InlineKeyboardMarkup]:
    line = vouch_line(amount)
    buttons = InlineKeyboardMarkup([[
        InlineKeyboardButton("Copy", copy_text=CopyTextButton(line)),  # grey
    ]])
    return escape(line), buttons
