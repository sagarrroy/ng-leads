// Auto-generated from Python Pydantic models.

export type ContentType = "EMAIL" | "LINKEDIN_REQ" | "LINKEDIN_DM" | "SMS" | "VOICEMAIL";

export interface GeneratedContent {
  id: string;
  leadId: string;
  type: ContentType;
  content: string;
  subjectLine?: string;
  variantOf?: string;
  abVariant?: "A" | "B" | "C" | "D";
  qualityScore?: number;
  approved: boolean;
  approvedAt?: string;
  usedInCampaign?: string;
  styleVersion: number;
  metadata?: Record<string, unknown>;
  createdAt: string;
}

export interface StyleProfile {
  id: string;
  name: string;
  voice?: string;
  openingPatterns?: string[];
  sentenceLength?: string;
  vocabularyLevel?: string;
  closingPatterns?: string[];
  sampleCount: number;
  samples: Array<{
    text: string;
    extractedFeatures?: Record<string, unknown>;
  }>;
  createdAt: string;
}
