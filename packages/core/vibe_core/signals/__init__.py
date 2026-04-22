"""Signal engine — detects 35+ buying signals from scraped/enriched data."""

from .engine import SignalEngine
from .types import SignalType, SIGNAL_WARMTH

__all__ = ["SignalEngine", "SignalType", "SIGNAL_WARMTH"]
