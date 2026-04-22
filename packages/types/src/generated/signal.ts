// Auto-generated from Python Pydantic models.

export type SignalType =
  | "FUNDING_ROUND" | "HIRING_SURGE" | "LAYOFFS" | "TECH_CHANGE" | "EXPANSION"
  | "LEADERSHIP_CHANGE" | "PRODUCT_LAUNCH" | "PATENT_FILING" | "GOVT_CONTRACT" | "ACQUISITION"
  | "JOB_POSTING_REV" | "G2_NEGATIVE_REVIEW" | "REDDIT_QUESTION" | "COMPETITOR_REVIEW_READING"
  | "GLASSDOOR_UNHAPPY" | "PRODUCT_HUNT_LAUNCH" | "EVENT_ATTENDANCE" | "TWITTER_LOOKING_FOR"
  | "G2_CATEGORY_RESEARCH" | "STACKOVERFLOW_ACTIVITY"
  | "NO_WEBSITE" | "WIX_PLACEHOLDER" | "STRONG_REVIEWS" | "LICENSE_ACTIVE"
  | "HIGH_REVIEW_VOLUME" | "NO_SOCIAL_PRESENCE" | "COMPETITOR_HAS_WEBSITE" | "REVIEW_TREND_UP"
  | "GITHUB_ACTIVE_REPOS" | "NPM_HIGH_DOWNLOADS" | "OPEN_SOURCE_CONTRIBUTION"
  | "CUSTOM";

export const SIGNAL_WARMTH: Record<SignalType, number> = {
  FUNDING_ROUND: 75,
  HIRING_SURGE: 60,
  LAYOFFS: 55,
  TECH_CHANGE: 55,
  EXPANSION: 70,
  LEADERSHIP_CHANGE: 65,
  PRODUCT_LAUNCH: 45,
  PATENT_FILING: 70,
  GOVT_CONTRACT: 80,
  ACQUISITION: 60,
  JOB_POSTING_REV: 75,
  G2_NEGATIVE_REVIEW: 70,
  REDDIT_QUESTION: 60,
  COMPETITOR_REVIEW_READING: 60,
  GLASSDOOR_UNHAPPY: 65,
  PRODUCT_HUNT_LAUNCH: 50,
  EVENT_ATTENDANCE: 55,
  TWITTER_LOOKING_FOR: 65,
  G2_CATEGORY_RESEARCH: 55,
  STACKOVERFLOW_ACTIVITY: 50,
  NO_WEBSITE: 65,
  WIX_PLACEHOLDER: 60,
  STRONG_REVIEWS: 50,
  LICENSE_ACTIVE: 45,
  HIGH_REVIEW_VOLUME: 55,
  NO_SOCIAL_PRESENCE: 40,
  COMPETITOR_HAS_WEBSITE: 60,
  REVIEW_TREND_UP: 50,
  GITHUB_ACTIVE_REPOS: 60,
  NPM_HIGH_DOWNLOADS: 55,
  OPEN_SOURCE_CONTRIBUTION: 55,
  CUSTOM: 50,
};

export interface Signal {
  id: string;
  companyId: string;
  type: SignalType;
  source: string;
  sourceUrl?: string;
  headline: string;
  summary?: string;
  detectedAt: string;
  confidence: number;
  urgency: number;
  warmthScore: number;
  rawData?: Record<string, unknown>;
  createdAt: string;
}

export const SIGNAL_SOURCE_COLORS: Record<string, { bg: string; text: string }> = {
  crunchbase: { bg: "bg-purple-500/20", text: "text-purple-400" },
  bing_places: { bg: "bg-blue-500/20", text: "text-blue-400" },
  yelp: { bg: "bg-red-500/20", text: "text-red-400" },
  reddit: { bg: "bg-orange-500/20", text: "text-orange-400" },
  github: { bg: "bg-gray-500/20", text: "text-gray-300" },
  g2: { bg: "bg-teal-500/20", text: "text-teal-400" },
  linkedin: { bg: "bg-sky-500/20", text: "text-sky-400" },
  state_license: { bg: "bg-amber-500/20", text: "text-amber-400" },
};
