"""Main bot entry point for InnerDrew."""

import logging
import sys

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

from .config import SLACK_BOT_TOKEN, SLACK_APP_TOKEN, DREW_USER_ID
from .triggers import check_triggers
from .responder import generate_response

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# Initialize the Slack app
app = App(token=SLACK_BOT_TOKEN)


@app.event("message")
def handle_message(event: dict, say) -> None:
    """Handle incoming messages and respond to Drew's triggers."""
    # Ignore messages without text (e.g., file uploads, deletions)
    if "text" not in event:
        return

    # Ignore bot messages and message edits
    if event.get("subtype") in ("bot_message", "message_changed", "message_deleted"):
        return

    # Only respond to Drew
    user_id = event.get("user")
    if user_id != DREW_USER_ID:
        return

    text = event["text"]
    channel = event["channel"]

    logger.info(f"Drew said: {text}")

    # Check for triggers
    result = check_triggers(text)
    if not result.triggered:
        logger.debug("No trigger matched")
        return

    logger.info(f"Trigger matched: {result.trigger_type}")

    # Generate response
    response = generate_response(result.trigger_type, text)
    if response:
        logger.info(f"Responding: {response}")
        say(text=response, channel=channel)
    else:
        logger.warning("Failed to generate response")


def main() -> None:
    """Start the bot."""
    # Validate configuration
    missing = []
    if not SLACK_BOT_TOKEN:
        missing.append("SLACK_BOT_TOKEN")
    if not SLACK_APP_TOKEN:
        missing.append("SLACK_APP_TOKEN")
    if not DREW_USER_ID:
        missing.append("DREW_USER_ID")

    if missing:
        logger.error(f"Missing required environment variables: {', '.join(missing)}")
        sys.exit(1)

    logger.info(f"Starting InnerDrew bot, monitoring user {DREW_USER_ID}")

    handler = SocketModeHandler(app, SLACK_APP_TOKEN)
    handler.start()


if __name__ == "__main__":
    main()
