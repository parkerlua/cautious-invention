# Mm helper

Telegram group bot for @LateLegit's middleman service. By default, @floral can run the commands.

## Commands (owner only, in groups)

| Command | What it posts |
|---|---|
| `.MM Start` | Sets the owner's **Middleman** title or member tag when permitted, then posts the impersonator warning with a **Terms of Service** button in Telegram's default style |
| `.vouch` | Thanks @Floral with a green **Click here to vouch** button above a **Copy Message** button in Telegram's default style that copies `Vouch @LateLegit $AMOUNT MM/Proxy` |
| `.onsite` | Posts the on-site verification screenshot with instructions and a blue **OGUsers** button linking to `https://oguser.com/how` |
| `.MML` | Posts the deal details checklist and the fee of 1% with a $1 minimum |

The amount comes from the group title. Any of these work: `MM | $150`, `$1,200.50 deal`, `150$`, `150 USD`.
If no amount is found, the copy button uses `$?`.

## Setup

1. Create the bot with @BotFather and copy the token.
2. In @BotFather, send `/setprivacy` → pick the bot → **Disable**.
   Without this the bot can't see messages that start with `.` in groups.
   (Making it a group admin also works.)
3. Install and run:

   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   # Create a .env file and set BOT_TOKEN (and optionally OWNER_ID).
   python main.py
   ```

4. Add the bot to a group and grant it permission to delete messages. Each command attempts to delete its trigger message before posting a reply.

## Notes

- Button colors need a recent Telegram app (Feb 2026+). Older apps show plain buttons.
- Set `OWNER_ID` so the bot keys on your account ID rather than only your username.
- The default pack is `EvaluateEmojis`. The warning uses the second-to-last emoji and the contact heading uses the last emoji. You can override the pack with `EMOJI_PACK`. Telegram requires an eligible bot to display custom emoji.
- The bot can set an admin title in a supergroup for admins it promoted, or a regular member tag with the Manage Tags permission. The group creator can set their title manually.
- The "archived in 60 minutes" line is text only. The bot doesn't close the chat (yet).
- Never commit `.env`.
