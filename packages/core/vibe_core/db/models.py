"""SQLModel + Pydantic models — mirrors Prisma schema for TypeScript frontend."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Any

from pydantic import BaseModel, ConfigDict, Field
from sqlmodel import JSON, Column, DateTime, Field as SQLField, Relationship, SQLModel

# ─── Signal Types ────────────────────────────────────────────────────────────

SIGNAL_TYPES = [
    # Company Health
    "FUNDING_ROUND",
    "HIRING_SURGE",
    "LAYOFFS",
    "TECH_CHANGE",
    "EXPANSION",
    "LEADERSHIP_CHANGE",
    "PRODUCT_LAUNCH",
    "PATENT_FILING",
    "GOVT_CONTRACT",
    "ACQUISITION",
    # Intent-Aware
    "JOB_POSTING_REV",
    "G2_NEGATIVE_REVIEW",
    "REDDIT_QUESTION",
    "COMPETITOR_REVIEW_READING",
    "GLASSDOOR_UNHAPPY",
    "PRODUCT_HUNT_LAUNCH",
    "EVENT_ATTENDANCE",
    "TWITTER_LOOKING_FOR",
    "G2_CATEGORY_RESEARCH",
    "STACKOVERFLOW_ACTIVITY",
    # SMB No-Website
    "NO_WEBSITE",
    "WIX_PLACEHOLDER",
    "STRONG_REVIEWS",
    "LICENSE_ACTIVE",
    "HIGH_REVIEW_VOLUME",
    "NO_SOCIAL_PRESENCE",
    "COMPETITOR_HAS_WEBSITE",
    "REVIEW_TREND_UP",
    # DevTools
    "GITHUB_ACTIVE_REPOS",
    "NPM_HIGH_DOWNLOADS",
    "OPEN_SOURCE_CONTRIBUTION",
    # Custom
    "CUSTOM",
]

SIGNAL_WARMTH: dict[str, float] = {
    "FUNDING_ROUND": 75,
    "HIRING_SURGE": 60,
    "LAYOFFS": 55,
    "TECH_CHANGE": 55,
    "EXPANSION": 70,
    "LEADERSHIP_CHANGE": 65,
    "PRODUCT_LAUNCH": 45,
    "PATENT_FILING": 70,
    "GOVT_CONTRACT": 80,
    "ACQUISITION": 60,
    "JOB_POSTING_REV": 75,
    "G2_NEGATIVE_REVIEW": 70,
    "REDDIT_QUESTION": 60,
    "COMPETITOR_REVIEW_READING": 60,
    "GLASSDOOR_UNHAPPY": 65,
    "PRODUCT_HUNT_LAUNCH": 50,
    "EVENT_ATTENDANCE": 55,
    "TWITTER_LOOKING_FOR": 65,
    "G2_CATEGORY_RESEARCH": 55,
    "STACKOVERFLOW_ACTIVITY": 50,
    "NO_WEBSITE": 65,
    "WIX_PLACEHOLDER": 60,
    "STRONG_REVIEWS": 50,
    "LICENSE_ACTIVE": 45,
    "HIGH_REVIEW_VOLUME": 55,
    "NO_SOCIAL_PRESENCE": 40,
    "COMPETITOR_HAS_WEBSITE": 60,
    "REVIEW_TREND_UP": 50,
    "GITHUB_ACTIVE_REPOS": 60,
    "NPM_HIGH_DOWNLOADS": 55,
    "OPEN_SOURCE_CONTRIBUTION": 55,
    "CUSTOM": 50,
}

WARMTH_TIERS = ["ICE_COLD", "COLD", "WARM", "HOT", "ON_FIRE"]
LEAD_STATUSES = ["NEW", "RESEARCHING", "QUALIFIED", "IN_CAMPAIGN", "CONTACTED", "REPLIED", "CONVERTED", "DISQUALIFIED"]
CAMPAIGN_STATUSES = ["DRAFT", "ACTIVE", "PAUSED", "COMPLETED"]
WORKFLOW_STATUSES = ["PENDING", "RUNNING", "WAITING_REVIEW", "COMPLETED", "FAILED"]
CHANNELS = ["email", "linkedin", "sms", "voicemail", "twitter", "reddit"]
CONTENT_TYPES = ["EMAIL", "LINKEDIN_REQ", "LINKEDIN_DM", "SMS", "VOICEMAIL"]


def warmth_tier_from_score(score: int) -> str:
    if score >= 86:
        return "ON_FIRE"
    if score >= 66:
        return "HOT"
    if score >= 41:
        return "WARM"
    if score >= 16:
        return "COLD"
    return "ICE_COLD"


# ─── SQLModel (database tables) ───────────────────────────────────────────────

class Company(SQLModel, table=True):
    __tablename__ = "company"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    domain: str | None = SQLField(default=None, unique=True, index=True)
    name: str = SQLField(index=True)
    industry: str | None = SQLField(default=None, index=True)
    size: str | None = SQLField(default=None)
    location: str | None = SQLField(default=None)
    city: str | None = SQLField(default=None)
    state: str | None = SQLField(default=None)
    country: str | None = SQLField(default=None)
    has_website: bool = SQLField(default=True, index=True)
    tech_stack: dict | None = SQLField(default=None, sa_column=Column(JSON))
    social_links: dict | None = SQLField(default=None, sa_column=Column(JSON))
    reviews: dict | None = SQLField(default=None, sa_column=Column(JSON))
    meta: dict | None = SQLField(default=None, sa_column=Column(JSON))
    funding_stage: str | None = SQLField(default=None)
    last_funding_date: datetime | None = SQLField(default=None)
    last_funding_amount: str | None = SQLField(default=None)
    license_number: str | None = SQLField(default=None)
    license_status: str | None = SQLField(default=None)
    license_state: str | None = SQLField(default=None)
    crunchbase_url: str | None = SQLField(default=None)
    linkedin_url: str | None = SQLField(default=None)
    crunchbase_id: str | None = SQLField(default=None)
    created_at: datetime = SQLField(default_factory=datetime.utcnow)
    updated_at: datetime = SQLField(default_factory=datetime.utcnow)

    signals: list["Signal"] = Relationship(back_populates="company")
    leads: list["Lead"] = Relationship(back_populates="company")


class Signal(SQLModel, table=True):
    __tablename__ = "signal"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    company_id: str = SQLField(foreign_key="company.id", index=True)
    company: Company = Relationship(back_populates="signals")
    type: str = SQLField(index=True)
    source: str = SQLField()
    source_url: str | None = SQLField(default=None)
    headline: str = SQLField()
    summary: str | None = SQLField(default=None)
    detected_at: datetime = SQLField(default_factory=datetime.utcnow)
    confidence: float = SQLField(default=0.5)
    urgency: float = SQLField(default=0.5)
    warmth_score: float = SQLField(default=0.0)
    raw_data: dict | None = SQLField(default=None, sa_column=Column(JSON))
    created_at: datetime = SQLField(default_factory=datetime.utcnow)

    conversions: list["SignalConversion"] = Relationship(back_populates="signal")
    lead_signals: list["LeadSignal"] = Relationship(back_populates="signal")


class Lead(SQLModel, table=True):
    __tablename__ = "lead"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    company_id: str = SQLField(foreign_key="company.id", index=True)
    company: Company = Relationship(back_populates="leads")
    first_name: str | None = SQLField(default=None)
    last_name: str | None = SQLField(default=None)
    title: str | None = SQLField(default=None)
    seniority: str | None = SQLField(default=None)
    department: str | None = SQLField(default=None)
    email_work: str | None = SQLField(default=None, index=True)
    email_personal: str | None = SQLField(default=None)
    email_status: str = SQLField(default="unverified")
    phone: str | None = SQLField(default=None)
    phone_type: str | None = SQLField(default=None)
    linkedin_url: str | None = SQLField(default=None)
    linkedin_id: str | None = SQLField(default=None)
    icp_fit_score: int = SQLField(default=0)
    signal_score: int = SQLField(default=0)
    engagement_score: int = SQLField(default=0)
    composite_score: int = SQLField(default=0)
    warmth_tier: str = SQLField(default="COLD")
    status: str = SQLField(default="NEW", index=True)
    last_contacted_at: datetime | None = SQLField(default=None)
    last_email_sent_at: datetime | None = SQLField(default=None)
    last_reply_at: datetime | None = SQLField(default=None)
    research_data: dict | None = SQLField(default=None, sa_column=Column(JSON))
    hunter_id: str | None = SQLField(default=None)
    rocketreach_id: str | None = SQLField(default=None)
    created_at: datetime = SQLField(default_factory=datetime.utcnow)
    updated_at: datetime = SQLField(default_factory=datetime.utcnow)

    contents: list["GeneratedContent"] = Relationship(back_populates="lead")
    campaign_leads: list["CampaignLead"] = Relationship(back_populates="lead")
    email_events: list["EmailEvent"] = Relationship(back_populates="lead")
    lead_signals: list["LeadSignal"] = Relationship(back_populates="lead")


class LeadSignal(SQLModel, table=True):
    __tablename__ = "lead_signal"

    lead_id: str = SQLField(foreign_key="lead.id", primary_key=True)
    lead: Lead = Relationship(back_populates="lead_signals")
    signal_id: str = SQLField(foreign_key="signal.id", primary_key=True)
    signal: Signal = Relationship(back_populates="lead_signals")


class GeneratedContent(SQLModel, table=True):
    __tablename__ = "generated_content"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    lead_id: str = SQLField(foreign_key="lead.id", index=True)
    lead: Lead = Relationship(back_populates="contents")
    type: str = SQLField()
    content: str = SQLField(sa_column=Column(JSON))
    subject_line: str | None = SQLField(default=None)
    variant_of: str | None = SQLField(default=None)
    ab_variant: str | None = SQLField(default=None)
    quality_score: int | None = SQLField(default=None)
    approved: bool = SQLField(default=False)
    approved_at: datetime | None = SQLField(default=None)
    used_in_campaign: str | None = SQLField(default=None)
    style_version: int = SQLField(default=1)
    meta: dict | None = SQLField(default=None, sa_column=Column(JSON))
    created_at: datetime = SQLField(default_factory=datetime.utcnow)


class Campaign(SQLModel, table=True):
    __tablename__ = "campaign"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    name: str = SQLField()
    status: str = SQLField(default="DRAFT", index=True)
    icp_config: dict = SQLField(default_factory=dict, sa_column=Column(JSON))
    channels: list[str] = SQLField(default_factory=list, sa_column=Column(JSON))
    tone: str = SQLField(default="friendly")
    style_profile_id: str | None = SQLField(default=None)
    sending_domains: list[dict] = SQLField(default_factory=list, sa_column=Column(JSON))
    smtp_config: dict | None = SQLField(default=None, sa_column=Column(JSON))
    daily_volume_limit: int | None = SQLField(default=None)
    sequence_steps: list[dict] = SQLField(default_factory=list, sa_column=Column(JSON))
    memory_ref: str | None = SQLField(default=None)
    created_at: datetime = SQLField(default_factory=datetime.utcnow)
    updated_at: datetime = SQLField(default_factory=datetime.utcnow)

    leads: list["CampaignLead"] = Relationship(back_populates="campaign")


class CampaignLead(SQLModel, table=True):
    __tablename__ = "campaign_lead"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    campaign_id: str = SQLField(foreign_key="campaign.id", index=True)
    campaign: Campaign = Relationship(back_populates="leads")
    lead_id: str = SQLField(foreign_key="lead.id", index=True)
    lead: Lead = Relationship(back_populates="campaign_leads")
    sequence_step: int = SQLField(default=0)
    status: str = SQLField(default="PENDING")
    content_id: str | None = SQLField(default=None)
    sent_at: datetime | None = SQLField(default=None)
    delivered_at: datetime | None = SQLField(default=None)
    opened_at: datetime | None = SQLField(default=None)
    replied_at: datetime | None = SQLField(default=None)
    message_id: str | None = SQLField(default=None)
    channel: str = SQLField(default="email")
    ab_variant: str | None = SQLField(default=None)


class EmailEvent(SQLModel, table=True):
    __tablename__ = "email_event"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    lead_id: str = SQLField(foreign_key="lead.id", index=True)
    lead: Lead = Relationship(back_populates="email_events")
    campaign_id: str | None = SQLField(default=None, index=True)
    event_type: str = SQLField()
    timestamp: datetime = SQLField(default_factory=datetime.utcnow)
    meta: dict | None = SQLField(default=None, sa_column=Column(JSON))


class SignalConversion(SQLModel, table=True):
    __tablename__ = "signal_conversion"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    signal_id: str = SQLField(foreign_key="signal.id", index=True)
    signal: Signal = Relationship(back_populates="conversions")
    lead_id: str | None = SQLField(default=None)
    campaign_id: str | None = SQLField(default=None)
    converted: bool = SQLField(default=False)
    revenue: float | None = SQLField(default=None)
    converted_at: datetime | None = SQLField(default=None)
    notes: str | None = SQLField(default=None)
    created_at: datetime = SQLField(default_factory=datetime.utcnow)


class ContentStyle(SQLModel, table=True):
    __tablename__ = "content_style"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    name: str = SQLField()
    voice: str | None = SQLField(default=None)
    opening_patterns: list[str] | None = SQLField(default=None, sa_column=Column(JSON))
    sentence_length: str | None = SQLField(default=None)
    vocabulary_level: str | None = SQLField(default=None)
    closing_patterns: list[str] | None = SQLField(default=None, sa_column=Column(JSON))
    sample_count: int = SQLField(default=0)
    samples: list[dict] = SQLField(default_factory=list, sa_column=Column(JSON))
    created_at: datetime = SQLField(default_factory=datetime.utcnow)
    updated_at: datetime = SQLField(default_factory=datetime.utcnow)


class WorkflowJob(SQLModel, table=True):
    __tablename__ = "workflow_job"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    type: str = SQLField(index=True)
    status: str = SQLField(default="PENDING", index=True)
    checkpoint: bytes | None = SQLField(default=None)
    progress: int = SQLField(default=0)
    current_node: str | None = SQLField(default=None)
    agent_logs: list[dict] | None = SQLField(default=None, sa_column=Column(JSON))
    input: dict = SQLField(default_factory=dict, sa_column=Column(JSON))
    output: dict | None = SQLField(default=None, sa_column=Column(JSON))
    error: str | None = SQLField(default=None)
    started_at: datetime | None = SQLField(default=None)
    completed_at: datetime | None = SQLField(default=None)
    created_at: datetime = SQLField(default_factory=datetime.utcnow)


class Setting(SQLModel, table=True):
    __tablename__ = "setting"

    id: str | None = SQLField(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    key: str = SQLField(unique=True)
    value: dict = SQLField(default_factory=dict, sa_column=Column(JSON))
    updated_at: datetime = SQLField(default_factory=datetime.utcnow)


# ─── Pydantic DTOs (for API serialization) ────────────────────────────────────

class CompanyDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    domain: str | None = None
    name: str
    industry: str | None = None
    size: str | None = None
    location: str | None = None
    city: str | None = None
    state: str | None = None
    country: str | None = None
    has_website: bool = True
    funding_stage: str | None = None
    linkedin_url: str | None = None
    crunchbase_url: str | None = None
    created_at: datetime
    updated_at: datetime


class SignalDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    company_id: str
    type: str
    source: str
    source_url: str | None = None
    headline: str
    summary: str | None = None
    detected_at: datetime
    confidence: float
    urgency: float
    warmth_score: float


class LeadDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    company_id: str
    first_name: str | None = None
    last_name: str | None = None
    title: str | None = None
    seniority: str | None = None
    department: str | None = None
    email_work: str | None = None
    email_status: str = "unverified"
    phone: str | None = None
    linkedin_url: str | None = None
    icp_fit_score: int = 0
    signal_score: int = 0
    engagement_score: int = 0
    composite_score: int = 0
    warmth_tier: str = "COLD"
    status: str = "NEW"
    last_contacted_at: datetime | None = None
    research_data: dict | None = None
    created_at: datetime
    updated_at: datetime


class CampaignDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    status: str = "DRAFT"
    icp_config: dict = Field(default_factory=dict)
    channels: list[str] = Field(default_factory=list)
    tone: str = "friendly"
    sending_domains: list[dict] = Field(default_factory=list)
    daily_volume_limit: int | None = None
    sequence_steps: list[dict] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime


class WorkflowJobDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    type: str
    status: str = "PENDING"
    progress: int = 0
    current_node: str | None = None
    agent_logs: list[dict] = Field(default_factory=list)
    input: dict = Field(default_factory=dict)
    output: dict | None = None
    error: str | None = None
    started_at: datetime | None = None
    completed_at: datetime | None = None
    created_at: datetime
