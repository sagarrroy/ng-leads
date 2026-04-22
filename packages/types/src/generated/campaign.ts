// Auto-generated from Python Pydantic models.

export type CampaignStatus = "DRAFT" | "ACTIVE" | "PAUSED" | "COMPLETED";
export type Channel = "email" | "linkedin" | "sms" | "voicemail" | "twitter" | "reddit";

export interface ICPTarget {
  industries?: string[];
  size?: string[];
  location?: string[];
  channels?: Channel[];
  signals?: string[];
  warmthMin?: number;
}

export interface SequenceStep {
  step: number;
  channel: Channel;
  delayDays: number;
  templateId?: string;
  condition?: string;
}

export interface SendingDomain {
  domain: string;
  warmupStatus: "cold" | "warming" | "warmed";
  dailyLimit: number;
  sending: number;
}

export interface Campaign {
  id: string;
  name: string;
  status: CampaignStatus;
  icpConfig: ICPTarget;
  channels: Channel[];
  tone: "formal" | "casual" | "friendly";
  styleProfileId?: string;
  sendingDomains: SendingDomain[];
  dailyVolumeLimit?: number;
  sequenceSteps: SequenceStep[];
  memoryRef?: string;
  createdAt: string;
  updatedAt: string;
}

export interface CampaignStats {
  id: string;
  totalLeads: number;
  sent: number;
  delivered: number;
  opened: number;
  replied: number;
  bounced: number;
  replyRate: number;
}
