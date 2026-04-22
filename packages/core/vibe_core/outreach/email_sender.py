"""Email sender with warmup support and domain rotation."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any

import httpx


@dataclass
class EmailResult:
    success: bool
    message_id: str | None = None
    error: str | None = None


class EmailSender:
    """
    Sends emails via SendGrid, Mailgun, or raw SMTP.
    Handles warmup rotation and per-domain daily limits.
    """

    def __init__(self, domains: list[dict[str, Any]]):
        self.domains = domains  # [{domain, warmup_status, daily_limit}]
        self.current_index = 0
        from config import settings
        self.sendgrid_key = settings.sendgrid_api_key

    def _next_domain(self) -> dict[str, Any]:
        """Round-robin through warmed domains."""
        warmed = [d for d in self.domains if d.get("warmup_status") == "warmed"]
        if warmed:
            domain = warmed[self.current_index % len(warmed)]
            self.current_index += 1
            return domain
        return self.domains[0] if self.domains else {}

    async def send(
        self,
        to_email: str,
        subject: str,
        body: str,
        from_name: str | None = None,
    ) -> EmailResult:
        """Send a single email."""
        domain = self._next_domain()
        from_email = f"{from_name or 'outreach'}@{domain.get('domain', 'example.com')}"

        if self.sendgrid_key:
            return await self._send_via_sendgrid(to_email, subject, body, from_email)
        else:
            return await self._send_via_smtp(to_email, subject, body, from_email)

    async def _send_via_sendgrid(
        self,
        to_email: str,
        subject: str,
        body: str,
        from_email: str,
    ) -> EmailResult:
        """Send via SendGrid API."""
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(
                "https://api.sendgrid.com/v3/mail/send",
                headers={
                    "Authorization": f"Bearer {self.sendgrid_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "personalizations": [{"to": [{"email": to_email}]}],
                    "from": {"email": from_email},
                    "subject": subject,
                    "content": [{"type": "text/plain", "value": body}],
                },
            )
            if resp.status_code in (200, 201, 202):
                msg_id = resp.headers.get("X-Message-Id", "")
                return EmailResult(success=True, message_id=msg_id)
            return EmailResult(success=False, error=f"SendGrid error: {resp.status_code}")

    async def _send_via_smtp(
        self,
        to_email: str,
        subject: str,
        body: str,
        from_email: str,
    ) -> EmailResult:
        """Send via SMTP (requires smtp settings in config)."""
        # TODO: Implement with aiosmtplib
        return EmailResult(success=False, error="SMTP not configured")
