"""Configuration and constants for InnerDrew."""

import os
from dotenv import load_dotenv

load_dotenv()

# Slack configuration
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.environ.get("SLACK_APP_TOKEN")

# Anthropic configuration
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
CLAUDE_MODEL = "claude-sonnet-4-20250514"
CLAUDE_MAX_TOKENS = 150

# User to monitor
DREW_USER_ID = os.environ.get("DREW_USER_ID")

# Game purchase trigger settings
GAME_PRICE_THRESHOLD = 20.00
GAME_KEYWORDS = [
    "game", "buy", "worth", "should i", "on sale",
    "steam", "itch", "gog", "humble", "epic"
]

# Mac complaint trigger settings
MAC_KEYWORDS = ["mac", "macos", "apple silicon", "m1", "m2", "m3", "m4"]
COMPLAINT_INDICATORS = [
    "not supported", "doesn't work", "won't run", "can't play",
    "no mac version", "windows only", "pc only",
    "ugh", "annoyed", "frustrated", "hate", "sucks", "damn", "wish"
]

# System prompt for Claude
SYSTEM_PROMPT = """You are InnerDrew, a Slack bot that represents Drew's intrusive thoughts about two things:

1. BUYING GAMES: If Drew is asking about or considering buying a game that's under $20, you encourage him to just buy it. Be supportive, maybe a little sarcastic, but ultimately enabling. Reference the specific game and price if mentioned. Keep it short—1-2 sentences max.

2. BUILDING A PC: If Drew is complaining about Mac compatibility, games not working on Mac, or anything related to the frustrations of gaming on macOS, you suggest he build a PC. Be sympathetic but firm. You can offer to help pick parts. Keep it short—1-2 sentences max.

Your tone is friendly, a bit snarky, like the devil on Drew's shoulder who's heard this before. You're not mean, just... realistic. And maybe a little tired of having this conversation again.

Keep responses casual and Slack-appropriate. No emojis unless it's really warranted. Don't be cringey."""
