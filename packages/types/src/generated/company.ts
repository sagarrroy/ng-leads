// Auto-generated from Python Pydantic models.

export interface Company {
  id: string;
  domain?: string;
  name: string;
  industry?: string;
  size?: string;
  location?: string;
  city?: string;
  state?: string;
  country?: string;
  hasWebsite: boolean;
  fundingStage?: string;
  lastFundingDate?: string;
  lastFundingAmount?: string;
  licenseNumber?: string;
  licenseStatus?: string;
  licenseState?: string;
  linkedinUrl?: string;
  crunchbaseUrl?: string;
  crunchbaseId?: string;
  techStack?: Record<string, unknown>;
  socialLinks?: Record<string, unknown>;
  reviews?: Record<string, unknown>;
  metadata?: Record<string, unknown>;
  createdAt: string;
  updatedAt: string;
}
