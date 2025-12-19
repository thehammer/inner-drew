"""Claude API integration for generating responses."""

import logging

import anthropic

from .config import ANTHROPIC_API_KEY, CLAUDE_MODEL, CLAUDE_MAX_TOKENS, SYSTEM_PROMPT

logger = logging.getLogger(__name__)

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def generate_response(trigger_type: str, message_text: str) -> str | None:
    """
    Generate a response using Claude API.

    Args:
        trigger_type: Either "game" or "mac"
        message_text: Drew's original message

    Returns:
        Generated response text, or None if generation failed
    """
    try:
        response = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=CLAUDE_MAX_TOKENS,
            system=SYSTEM_PROMPT,
            messages=[{
                "role": "user",
                "content": f"Trigger type: {trigger_type}\n\nDrew's message: {message_text}"
            }]
        )

        if response.content and len(response.content) > 0:
            return response.content[0].text

        logger.warning("Claude returned empty response")
        return None

    except anthropic.APIConnectionError as e:
        logger.error(f"Failed to connect to Claude API: {e}")
        return None
    except anthropic.RateLimitError as e:
        logger.error(f"Claude API rate limit exceeded: {e}")
        return None
    except anthropic.APIStatusError as e:
        logger.error(f"Claude API error: {e.status_code} - {e.message}")
        return None
