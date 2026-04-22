"""Content generation module."""

from .email import generate_email, generate_email_variants
from .style_trainer import StyleTrainer

__all__ = ["generate_email", "generate_email_variants", "StyleTrainer"]
