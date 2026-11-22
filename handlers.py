import logging
import re

from telegram import Update
from telegram.constants import ParseMode
from telegram.error import TelegramError
from telegram.ext import ContextTypes, MessageHandler, filters

import messages as m
from config import OWNER_ID, OWNER_USERNAME

log = logging.getLogger(__name__)

START_RE = re.compile(r"^\.mm\s+start$", re.IGNORECASE)
VOUCH_RE = re.compile(r"^\.vouch$", re.IGNORECASE)


def is_owner(update: Update) -> bool:
    user = update.effective_user
    if user is None:
        return False
    if OWNER_ID:
        return user.id == OWNER_ID
    return (user.username or "").lower() == OWNER_USERNAME


async def _delete_command(update: Update) -> None:
    """Remove the trigger message so the chat stays clean (needs admin rights)."""
    try:
        await update.effective_message.delete()
    except TelegramError:
        pass


async def mm_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_owner(update):
        return
    await _delete_command(update)
    await update.effective_chat.send_message(
        m.START_TEXT, parse_mode=ParseMode.HTML, reply_markup=m.START_BUTTONS
    )


async def vouch(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_owner(update):
        return
    chat = update.effective_chat
    await _delete_command(update)
    await chat.send_message(m.VOUCH_TEXT, parse_mode=ParseMode.HTML, reply_markup=m.VOUCH_BUTTONS)

    amount = m.amount_from_title(chat.title)
    if amount is None:
        log.warning("No amount found in chat title %r", chat.title)
        amount = "?"
    text, buttons = m.vouch_copy(amount)
    await chat.send_message(text, parse_mode=ParseMode.HTML, reply_markup=buttons)


HANDLERS = [
    MessageHandler(filters.ChatType.GROUPS & filters.Regex(START_RE), mm_start),
    MessageHandler(filters.ChatType.GROUPS & filters.Regex(VOUCH_RE), vouch),
]
