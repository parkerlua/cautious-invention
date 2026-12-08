import logging
import re
from pathlib import Path

from telegram import InputFile, Update
from telegram.constants import ChatMemberStatus
from telegram.error import TelegramError
from telegram.ext import ContextTypes, MessageHandler, filters

import messages as m
from config import EMOJI_PACK, OWNER_ID, OWNER_USERNAME

log = logging.getLogger(__name__)

START_RE = re.compile(r"\A\s*\.mm\s+start\s*\Z", re.IGNORECASE)
VOUCH_RE = re.compile(r"\A\s*\.vouch\s*\Z", re.IGNORECASE)
ONSITE_RE = re.compile(r"\A\s*\.onsite\s*\Z", re.IGNORECASE)
MML_RE = re.compile(r"\A\s*\.mml\s*\Z", re.IGNORECASE)
ONSITE_PHOTO = Path(__file__).with_name("onsite-verification.png")


def is_owner(update: Update) -> bool:
    user = update.effective_user
    if user is None:
        return False
    if OWNER_ID:
        return user.id == OWNER_ID
    return (user.username or "").lower() == OWNER_USERNAME.lower()


async def _delete_command(update: Update) -> None:
    """Remove the trigger message so the chat stays clean (needs admin rights)."""
    message = update.effective_message
    try:
        await message.delete()
    except TelegramError as error:
        log.warning(
            "Could not delete command message %s in chat %s: %s",
            message.message_id,
            message.chat_id,
            error,
        )


async def _set_middleman_title(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.effective_chat
    user_id = update.effective_user.id
    try:
        member = await chat.get_member(user_id)
        if member.status == ChatMemberStatus.MEMBER:
            await context.bot.set_chat_member_tag(chat.id, user_id, "Middleman")
        elif member.status == ChatMemberStatus.ADMINISTRATOR:
            await chat.set_administrator_custom_title(user_id, "Middleman")
        else:
            log.info("Cannot set Middleman title for chat member with status %s", member.status)
    except TelegramError as error:
        log.warning("Could not set Middleman title in chat %s: %s", chat.id, error)


async def _start_emojis(context: ContextTypes.DEFAULT_TYPE) -> tuple[str | dict, str | dict]:
    warning, contact = "⚠️", "👤"
    if EMOJI_PACK:
        try:
            pack = await context.bot.get_sticker_set(EMOJI_PACK)
        except TelegramError as error:
            log.warning("Could not load custom emoji pack %s: %s", EMOJI_PACK, error)
        else:
            if len(pack.stickers) >= 2:
                first, second = pack.stickers[-2:]
                if first.custom_emoji_id and second.custom_emoji_id:
                    return (
                        {"type": "custom_emoji", "custom_emoji_id": first.custom_emoji_id,
                         "alternative_text": first.emoji or warning},
                        {"type": "custom_emoji", "custom_emoji_id": second.custom_emoji_id,
                         "alternative_text": second.emoji or contact},
                    )
            log.warning("Custom emoji pack %s needs at least two custom emoji", EMOJI_PACK)
    return warning, contact


async def _send_rich(update: Update, context: ContextTypes.DEFAULT_TYPE, blocks: list[dict],
                     **attachments: InputFile) -> None:
    payload = {
        "chat_id": update.effective_chat.id,
        "rich_message": {"blocks": blocks},
        **attachments,
    }
    await context.bot.do_api_request("sendRichMessage", api_kwargs=payload)


async def mm_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_owner(update):
        return
    await _delete_command(update)
    await _set_middleman_title(update, context)
    emojis = await _start_emojis(context)
    await _send_rich(update, context, m.start_blocks(*emojis))


async def vouch(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_owner(update):
        return
    chat = update.effective_chat
    await _delete_command(update)
    amount = m.amount_from_title(chat.title)
    if amount is None:
        log.warning("No amount found in chat title %r", chat.title)
        amount = "?"
    await _send_rich(update, context, m.vouch_blocks(amount))


async def onsite(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_owner(update):
        return
    await _delete_command(update)
    photo = InputFile(ONSITE_PHOTO.read_bytes(), filename=ONSITE_PHOTO.name)
    await _send_rich(update, context, m.ONSITE_BLOCKS, onsite_photo=photo)


async def mml(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not is_owner(update):
        return
    await _delete_command(update)
    await update.effective_chat.send_message(m.MML_TEXT)


HANDLERS = [
    MessageHandler(filters.ChatType.GROUPS & filters.Regex(START_RE), mm_start),
    MessageHandler(filters.ChatType.GROUPS & filters.Regex(VOUCH_RE), vouch),
    MessageHandler(filters.ChatType.GROUPS & filters.Regex(ONSITE_RE), onsite),
    MessageHandler(filters.ChatType.GROUPS & filters.Regex(MML_RE), mml),
]
