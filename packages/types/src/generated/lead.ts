// Auto-generated from Python Pydantic models.
// Run: pnpm generate:types to regenerate from packages/core/src/db/models.py

export type WarmthTier = "ICE_COLD" | "COLD" | "WARM" | "HOT" | "ON_FIRE";
export type LeadStatus = "NEW" | "RESEARCHING" | "QUALIFIED" | "IN_CAMPAIGN" | "CONTACTED" | "REPLIED" | "CONVERTED" | "DISQUALIFIED";
export type EmailStatus = "unverified" | "valid" | "invalid" | "bounced";

export interface Lead {
  id: string;
  companyId: string;
  firstName?: string;
  lastName?: string;
  title?: string;
  seniority?: string;
  department?: string;
  emailWork?: string;
  emailPersonal?: string;
  emailStatus: EmailStatus;
  phone?: string;
  phoneType?: string;
  linkedinUrl?: string;
  linkedinId?: string;
  icpFitScore: number;
  signalScore: number;
  engagementScore: number;
  compositeScore: number;
  warmthTier: WarmthTier;
  status: LeadStatus;
  lastContactedAt?: string;
  lastEmailSentAt?: string;
  lastReplyAt?: string;
  researchData?: Record<string, unknown>;
  hunterId?: string;
  rocketreachId?: string;
  createdAt: string;
  updatedAt: string;
}

export interface LeadWithCompany extends Lead {
  company: import("./company").Company;
  signals: import("./signal").Signal[];
  contents: import("./content").GeneratedContent[];
}

export const WARMTH_TIER_COLORS: Record<WarmthTier, { bg: string; text: string; border: string }> = {
  ON_FIRE: { bg: "bg-red-500/20", text: "text-red-400", border: "border-red-500/30" },
  HOT: { bg: "bg-orange-500/20", text: "text-orange-400", border: "border-orange-500/30" },
  WARM: { bg: "bg-amber-500/20", text: "text-amber-400", border: "border-amber-500/30" },
  COLD: { bg: "bg-emerald-500/20", text: "text-emerald-400", border: "border-emerald-500/30" },
  ICE_COLD: { bg: "bg-blue-500/20", text: "text-blue-400", border: "border-blue-500/30" },
};

export function warmthTierFromScore(score: number): WarmthTier {
  if (score >= 86) return "ON_FIRE";
  if (score >= 66) return "HOT";
  if (score >= 41) return "WARM";
  if (score >= 16) return "COLD";
  return "ICE_COLD";
}
