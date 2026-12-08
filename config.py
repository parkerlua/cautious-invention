import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.environ["BOT_TOKEN"]

# The only account allowed to trigger commands.
OWNER_USERNAME = os.getenv("OWNER_USERNAME", "floral").strip().lstrip("@")
CONTACT_USERNAME = "LateLegit"
# Optional but recommended: lock to your numeric user ID too, so commands
# keep working (and stay locked) even if the username changes.
OWNER_ID = int(os.getenv("OWNER_ID") or 0)

TOS_URL = os.getenv("TOS_URL", "https://t.me/latet0s")
VOUCH_URL = os.getenv("VOUCH_URL", "https://t.me/+J5Nib4BPxiwxMmFk")
EMOJI_PACK = (os.getenv("EMOJI_PACK", "").strip() or "EvaluateEmojis")
EMOJI_PACK = EMOJI_PACK.rstrip("/").removeprefix("https://t.me/addemoji/")
