# Mm helper

Telegram group bot for @floral's middleman service. It only responds to the owner.

## Commands (owner only, in groups)

| Command | What it posts |
|---|---|
| `.MM Start` | Impersonator warning + grey **Terms of Service** button (t.me/latet0s) |
| `.vouch` | Thank-you message + green **Click here to vouch** button (the vouch group invite link), then `Vouch @floral $AMOUNT MM/Proxy` with a grey **Copy** button |

The amount comes from the group title. Any of these work: `MM | $150`, `$1,200.50 deal`, `150$`, `150 USD`.
If no amount is found, the bot posts `$?`.

## Setup

1. Create the bot with @BotFather and copy the token.
2. In @BotFather, send `/setprivacy` → pick the bot → **Disable**.
   Without this the bot can't see messages that start with `.` in groups.
   (Making it a group admin also works.)
3. Install and run:

   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env   # fill in BOT_TOKEN (and OWNER_ID if you can)
   python main.py
   ```

4. Add the bot to a group. Make it admin if you want it to delete your `.MM Start` / `.vouch` messages after replying.

## Notes

- Button colors need a recent Telegram app (Feb 2026+). Older apps show plain buttons.
- Set `OWNER_ID` so the bot keys on your account ID rather than only your username.
- The "archived in 60 minutes" line is text only. The bot doesn't close the chat (yet).
- Never commit `.env`.
