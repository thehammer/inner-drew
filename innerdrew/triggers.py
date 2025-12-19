"""Message trigger detection logic for InnerDrew."""

import re
from dataclasses import dataclass

from .config import (
    GAME_PRICE_THRESHOLD,
    GAME_KEYWORDS,
    MAC_KEYWORDS,
    COMPLAINT_INDICATORS,
)

# Regex to find prices like $15, $9.99, $19.95
PRICE_PATTERN = re.compile(r"\$(\d+(?:\.\d{2})?)")


@dataclass
class TriggerResult:
    """Result of trigger detection."""
    triggered: bool
    trigger_type: str | None = None
    details: dict | None = None


def check_game_purchase_trigger(text: str) -> TriggerResult:
    """
    Check if message is about buying a game under $20.

    Conditions (ALL must be true):
    - Message contains a price under $20
    - Message contains game-related keywords
    """
    text_lower = text.lower()

    # Check for game-related keywords
    has_game_keyword = any(keyword in text_lower for keyword in GAME_KEYWORDS)
    if not has_game_keyword:
        return TriggerResult(triggered=False)

    # Check for price under threshold
    prices = PRICE_PATTERN.findall(text)
    if not prices:
        return TriggerResult(triggered=False)

    # Find the lowest price mentioned
    min_price = min(float(p) for p in prices)
    if min_price >= GAME_PRICE_THRESHOLD:
        return TriggerResult(triggered=False)

    return TriggerResult(
        triggered=True,
        trigger_type="game",
        details={"price": min_price}
    )


def check_mac_complaint_trigger(text: str) -> TriggerResult:
    """
    Check if message is complaining about Mac gaming.

    Conditions (ALL must be true):
    - Message contains Mac-related terms
    - Message contains complaint indicators
    """
    text_lower = text.lower()

    # Check for Mac-related terms
    has_mac_term = any(keyword in text_lower for keyword in MAC_KEYWORDS)
    if not has_mac_term:
        return TriggerResult(triggered=False)

    # Check for complaint indicators
    has_complaint = any(indicator in text_lower for indicator in COMPLAINT_INDICATORS)
    if not has_complaint:
        return TriggerResult(triggered=False)

    return TriggerResult(
        triggered=True,
        trigger_type="mac",
        details={}
    )


def check_triggers(text: str) -> TriggerResult:
    """
    Check all triggers against a message.

    Returns the first matching trigger, prioritizing game purchases.
    """
    # Check game purchase first
    result = check_game_purchase_trigger(text)
    if result.triggered:
        return result

    # Check Mac complaint
    result = check_mac_complaint_trigger(text)
    if result.triggered:
        return result

    return TriggerResult(triggered=False)
