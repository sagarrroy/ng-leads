"use client";

import { useState, useMemo } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Input } from "@/components/ui/input";
import { cn } from "@/lib/utils";
import {
  Users,
  Download,
  Search,
  Building2,
  Mail,
  MapPin,
  Star,
  ChevronUp,
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  X,
  Phone,
  Globe,
  Signal,
  TrendingUp,
  Calendar,
  ExternalLink,
} from "lucide-react";

// ─── Types ───────────────────────────────────────────────────────────────────

type WarmthTier = "ON_FIRE" | "HOT" | "WARM" | "COLD" | "ICE_COLD";
type LeadStatus = "NEW" | "RESEARCHING" | "QUALIFIED" | "IN_CAMPAIGN" | "CONTACTED" | "REPLIED";
type SortField = "name" | "company" | "title" | "warmth" | "score" | "status" | "lastContacted";
type SortDir = "asc" | "desc";

interface Signal {
  type: string;
  value: string;
  confidence: number;
}

interface Lead {
  id: string;
  firstName: string;
  lastName: string;
  company: string;
  title: string;
  warmth: WarmthTier;
  score: number;
  signals: Signal[];
  status: LeadStatus;
  email: string;
  phone: string;
  website?: string;
  location: string;
  lastContacted: Date | null;
  createdAt: Date;
}

// ─── Warmth Config ────────────────────────────────────────────────────────────

const warmthConfig: Record<WarmthTier, { label: string; badgeClass: string; gradient: string; textColor: string }> = {
  ON_FIRE: {
    label: "On Fire",
    badgeClass: "bg-red-500/20 text-red-400 border-red-500/30",
    gradient: "from-red-500/20 to-red-900/10",
    textColor: "text-red-400",
  },
  HOT: {
    label: "Hot",
    badgeClass: "bg-orange-500/20 text-orange-400 border-orange-500/30",
    gradient: "from-orange-500/20 to-orange-900/10",
    textColor: "text-orange-400",
  },
  WARM: {
    label: "Warm",
    badgeClass: "bg-amber-500/20 text-amber-400 border-amber-500/30",
    gradient: "from-amber-500/20 to-amber-900/10",
    textColor: "text-amber-400",
  },
  COLD: {
    label: "Cold",
    badgeClass: "bg-emerald-500/20 text-emerald-400 border-emerald-500/30",
    gradient: "from-emerald-500/20 to-emerald-900/10",
    textColor: "text-emerald-400",
  },
  ICE_COLD: {
    label: "Ice Cold",
    badgeClass: "bg-blue-500/20 text-blue-400 border-blue-500/30",
    gradient: "from-blue-500/20 to-blue-900/10",
    textColor: "text-blue-400",
  },
};

const statusConfig: Record<LeadStatus, { label: string; className: string }> = {
  NEW: { label: "New", className: "bg-cyan-500/10 text-cyan-400 border-cyan-500/20" },
  RESEARCHING: { label: "Researching", className: "bg-purple-500/10 text-purple-400 border-purple-500/20" },
  QUALIFIED: { label: "Qualified", className: "bg-emerald-500/10 text-emerald-400 border-emerald-500/20" },
  IN_CAMPAIGN: { label: "In Campaign", className: "bg-amber-500/10 text-amber-400 border-amber-500/20" },
  CONTACTED: { label: "Contacted", className: "bg-blue-500/10 text-blue-400 border-blue-500/20" },
  REPLIED: { label: "Replied", className: "bg-green-500/10 text-green-400 border-green-500/20" },
};

// ─── Mock Data Generation ─────────────────────────────────────────────────────

const signalPool = [
  { type: "no_website", label: "No website" },
  { type: "no_google_ads", label: "No Google ads" },
  { type: "50_reviews", label: "50+ reviews" },
  { type: "5_star", label: "5-star rating" },
  { type: "gov_contract", label: "Gov contract" },
  { type: "funding_round", label: "Funding round" },
  { type: "hiring_surge", label: "Hiring surge" },
  { type: "new_review", label: "New review" },
  { type: "active_license", label: "Active license" },
  { type: "local_seo", label: "Local SEO weak" },
  { type: "tech_blog", label: "Tech blog" },
  { type: "expansion", label: "Expansion move" },
  { type: "career_change", label: "Career change" },
  { type: "series_a", label: "Series A" },
  { type: "linkedin_active", label: "LinkedIn active" },
];

function generateMockLeads(): Lead[] {
  const firstNames = [
    "Mike", "Sarah", "Carlos", "Jennifer", "James", "Maria", "David", "Lisa",
    "Robert", "Amanda", "Tom", "Karen", "Kevin", "Nicole", "Brian", "Michelle",
    "Chris", "Patricia", "Daniel", "Linda", "Mark", "Elizabeth", "Steven", "Barbara",
    "Paul", "Susan", "Jeffrey", "Jessica", "Ryan", "Ashley", "Brandon", "Emily",
    "Matthew", "Megan", "Andrew", "Rachel", "Joshua", "Lauren", "Justin", "Samantha",
    "Jonathan", "Heather", "William", "Katherine", "Eric", "Stephanie", "Timothy", "Rebecca",
    "Gregory", "Victoria",
  ];

  const lastNames = [
    "Rodriguez", "Chen", "Williams", "Johnson", "Martinez", "Brown", "Garcia", "Taylor",
    "Anderson", "Thomas", "Jackson", "White", "Harris", "Martin", "Thompson", "Lee",
    "Walker", "Hall", "Allen", "Young", "King", "Wright", "Lopez", "Hill",
    "Scott", "Green", "Adams", "Baker", "Nelson", "Carter", "Mitchell", "Perez",
    "Roberts", "Turner", "Phillips", "Campbell", "Parker", "Evans", "Edwards", "Collins",
    "Stewart", "Sanchez", "Morris", "Rogers", "Reed", "Cook", "Morgan", "Bell",
    "Murphy", "Bailey",
  ];

  const companies = [
    "Rodriguez Plumbing & HVAC", "Elite Home Services", "Austin Premier Contractors",
    "DFW Roofing Experts", "Houston Plumbing Pros", "Reliable Air & Heat",
    "Five Star Contractors", "Apex Construction", "Blue Sky Services",
    "Capital Plumbing Group", "ProTex Coatings", "Titan Restoration",
    "Evergreen Landscaping", "Lone Star HVAC", "Metro Building Solutions",
    "RedRock Electric", "ClearWater Plumbing", "Summit Roofing Co",
    "Velocity Services", "Prime Home Repair", "Atlas Contracting",
    "Vanguard Properties", "Pinnacle Services", "IronClad Restoration",
    "Southern Comfort HVAC", "Gateway Electric", "Sterling Construction",
    "Bright Future Realty", "Premier Plumbing TX", "Alamo Construction",
    "Crown Home Services", "Delta Electric", "Frontier Builders",
    "Global Solutions Group", "Horizon Contractors", "Insight Solutions",
    "Jupiter Services", "Keystone Enterprises", "Legacy Contracting",
    "Maverick Electric", "Nexus Properties", "Omega Construction",
    "Patriot Builders", "Quantum Services", "Radiant Home Care",
    "Silverline Electric", "Thunderbolt HVAC", "Unity Contractors",
    "Vortex Solutions", "Zenith Group",
  ];

  const titles = ["Owner", "Founder", "President", "General Manager", "Contractor", "Director", "CEO", "Partner", "Operations Manager", "Service Manager"];
  const locations = [
    "Austin, TX", "Houston, TX", "Dallas, TX", "Fort Worth, TX",
    "San Antonio, TX", "Plano, TX", "Frisco, TX", "Round Rock, TX",
    "Arlington, TX", "Sugar Land, TX",
  ];
  const statuses: LeadStatus[] = ["NEW", "RESEARCHING", "QUALIFIED", "IN_CAMPAIGN", "CONTACTED", "REPLIED"];

  const warmthDistribution: WarmthTier[] = [
    ...Array(3).fill("ON_FIRE"),
    ...Array(8).fill("HOT"),
    ...Array(15).fill("WARM"),
    ...Array(14).fill("COLD"),
    ...Array(10).fill("ICE_COLD"),
  ];

  // Shuffle warmth distribution
  for (let i = warmthDistribution.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [warmthDistribution[i], warmthDistribution[j]] = [warmthDistribution[j], warmthDistribution[i]];
  }

  return Array.from({ length: 50 }, (_, i) => {
    const warmth = warmthDistribution[i];
    const score =
      warmth === "ON_FIRE"
        ? Math.floor(Math.random() * 15) + 85
        : warmth === "HOT"
        ? Math.floor(Math.random() * 15) + 70
        : warmth === "WARM"
        ? Math.floor(Math.random() * 15) + 55
        : warmth === "COLD"
        ? Math.floor(Math.random() * 15) + 40
        : Math.floor(Math.random() * 20) + 20;

    const signalCount = Math.floor(Math.random() * 3) + 1;
    const shuffledSignals = [...signalPool].sort(() => Math.random() - 0.5);
    const leadSignals = shuffledSignals.slice(0, signalCount).map((s) => ({
      type: s.type,
      value: s.label,
      confidence: Math.floor(Math.random() * 20) + 80,
    }));

    const companySlug = companies[i].toLowerCase().replace(/[^a-z]/g, "").replace(/\s+/g, "");

    const daysAgo = Math.floor(Math.random() * 60);
    const lastContacted = statuses[i % statuses.length] === "NEW"
      ? null
      : new Date(Date.now() - daysAgo * 24 * 60 * 60 * 1000);

    return {
      id: `lead-${i}`,
      firstName: firstNames[i],
      lastName: lastNames[i],
      company: companies[i],
      title: titles[i % titles.length],
      warmth,
      score,
      signals: leadSignals,
      status: statuses[i % statuses.length],
      email: `contact@${companySlug}.com`,
      phone: `(512) ${Math.floor(Math.random() * 900) + 100}-${Math.floor(Math.random() * 9000) + 1000}`,
      website: warmth !== "ICE_COLD" ? `https://${companySlug}.com` : undefined,
      location: locations[i % locations.length],
      lastContacted,
      createdAt: new Date(Date.now() - Math.floor(Math.random() * 90) * 24 * 60 * 60 * 1000),
    };
  });
}

const mockLeads = generateMockLeads();

// ─── Main Component ──────────────────────────────────────────────────────────

const PAGE_SIZE = 10;

export default function LeadsPage() {
  const [search, setSearch] = useState("");
  const [filterTier, setFilterTier] = useState<WarmthTier | "ALL">("ALL");
  const [sortField, setSortField] = useState<SortField>("score");
  const [sortDir, setSortDir] = useState<SortDir>("desc");
  const [page, setPage] = useState(1);
  const [selectedLead, setSelectedLead] = useState<Lead | null>(null);

  // Warmth tier counts
  const tierCounts = useMemo(() => {
    const counts: Record<WarmthTier | "ALL", number> = {
      ALL: mockLeads.length,
      ON_FIRE: 0,
      HOT: 0,
      WARM: 0,
      COLD: 0,
      ICE_COLD: 0,
    };
    mockLeads.forEach((l) => counts[l.warmth]++);
    return counts;
  }, []);

  // Filter + sort + paginate
  const filteredLeads = useMemo(() => {
    let result = mockLeads;

    if (filterTier !== "ALL") {
      result = result.filter((l) => l.warmth === filterTier);
    }

    if (search.trim()) {
      const q = search.toLowerCase();
      result = result.filter(
        (l) =>
          l.firstName.toLowerCase().includes(q) ||
          l.lastName.toLowerCase().includes(q) ||
          l.company.toLowerCase().includes(q) ||
          l.email.toLowerCase().includes(q)
      );
    }

    const warmthOrder: Record<WarmthTier, number> = {
      ON_FIRE: 0,
      HOT: 1,
      WARM: 2,
      COLD: 3,
      ICE_COLD: 4,
    };

    result = [...result].sort((a, b) => {
      let cmp = 0;
      switch (sortField) {
        case "name":
          cmp = `${a.firstName} ${a.lastName}`.localeCompare(`${b.firstName} ${b.lastName}`);
          break;
        case "company":
          cmp = a.company.localeCompare(b.company);
          break;
        case "title":
          cmp = a.title.localeCompare(b.title);
          break;
        case "warmth":
          cmp = warmthOrder[a.warmth] - warmthOrder[b.warmth];
          break;
        case "score":
          cmp = a.score - b.score;
          break;
        case "status":
          cmp = a.status.localeCompare(b.status);
          break;
        case "lastContacted":
          const aTime = a.lastContacted?.getTime() ?? 0;
          const bTime = b.lastContacted?.getTime() ?? 0;
          cmp = aTime - bTime;
          break;
      }
      return sortDir === "asc" ? cmp : -cmp;
    });

    return result;
  }, [filterTier, search, sortField, sortDir]);

  const totalPages = Math.ceil(filteredLeads.length / PAGE_SIZE);
  const paginatedLeads = filteredLeads.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE);

  const handleSort = (field: SortField) => {
    if (sortField === field) {
      setSortDir((d) => (d === "asc" ? "desc" : "asc"));
    } else {
      setSortField(field);
      setSortDir("desc");
    }
    setPage(1);
  };

  const SortIcon = ({ field }: { field: SortField }) => (
    <span className="inline-flex ml-1">
      {sortField === field ? (
        sortDir === "asc" ? (
          <ChevronUp className="w-3 h-3" />
        ) : (
          <ChevronDown className="w-3 h-3" />
        )
      ) : (
        <ChevronUp className="w-3 h-3 opacity-30" />
      )}
    </span>
  );

  const formatLastContacted = (date: Date | null): string => {
    if (!date) return "Never";
    const days = Math.floor((Date.now() - date.getTime()) / (1000 * 60 * 60 * 24));
    if (days === 0) return "Today";
    if (days === 1) return "Yesterday";
    if (days < 7) return `${days}d ago`;
    if (days < 30) return `${Math.floor(days / 7)}w ago`;
    return `${Math.floor(days / 30)}mo ago`;
  };

  const exportCSV = () => {
    const headers = ["Name", "Company", "Title", "Warmth Tier", "Score", "Signals", "Status", "Email", "Phone", "Location", "Last Contacted"];
    const rows = filteredLeads.map((l) => [
      `${l.firstName} ${l.lastName}`,
      l.company,
      l.title,
      warmthConfig[l.warmth].label,
      l.score.toString(),
      l.signals.map((s) => s.value).join("; "),
      statusConfig[l.status].label,
      l.email,
      l.phone,
      l.location,
      formatLastContacted(l.lastContacted),
    ]);
    const csv = [headers, ...rows].map((r) => r.map((c) => `"${c}"`).join(",")).join("\n");
    const blob = new Blob([csv], { type: "text/csv" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "leads-export.csv";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="p-8 max-w-full mx-auto">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <h1 className="text-4xl font-display font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
            Leads
          </h1>
          <p className="text-muted-foreground mt-1">
            {filteredLeads.length} of {mockLeads.length} leads
          </p>
        </div>
        <Button onClick={exportCSV} variant="outline" className="gap-2">
          <Download className="w-4 h-4" />
          Export CSV
        </Button>
      </div>

      {/* Warmth Tier Tabs */}
      <div className="flex gap-1 p-1 bg-secondary/30 rounded-xl mb-6 w-fit">
        {(["ALL", "ON_FIRE", "HOT", "WARM", "COLD", "ICE_COLD"] as const).map((tier) => (
          <button
            key={tier}
            onClick={() => {
              setFilterTier(tier);
              setPage(1);
            }}
            className={cn(
              "flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium transition-all",
              filterTier === tier
                ? "bg-primary/10 text-primary shadow-sm"
                : "text-muted-foreground hover:text-foreground"
            )}
          >
            {tier === "ALL" ? "All" : warmthConfig[tier].label}
            <span className="text-xs opacity-60">
              ({tierCounts[tier]})
            </span>
          </button>
        ))}
      </div>

      {/* Search */}
      <div className="relative max-w-md mb-6">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
        <Input
          value={search}
          onChange={(e) => {
            setSearch(e.target.value);
            setPage(1);
          }}
          placeholder="Search by name, company, email..."
          className="pl-10 bg-secondary/30"
        />
      </div>

      {/* Table */}
      <Card className="border-border/50">
        <CardContent className="p-0">
          <div className="overflow-x-auto">
            <table className="w-full min-w-[900px]">
              <thead>
                <tr className="border-b border-border">
                  {[
                    { field: "name" as SortField, label: "Name", className: "text-left" },
                    { field: "company" as SortField, label: "Company", className: "text-left" },
                    { field: "title" as SortField, label: "Title", className: "text-left" },
                    { field: "warmth" as SortField, label: "Warmth", className: "text-left" },
                    { field: "score" as SortField, label: "Score", className: "text-right" },
                    { field: null, label: "Signals", className: "text-left" },
                    { field: "status" as SortField, label: "Status", className: "text-left" },
                    { field: "lastContacted" as SortField, label: "Last Contact", className: "text-left" },
                  ].map((col) => (
                    <th
                      key={col.label}
                      className={cn(
                        "py-3 px-4 text-xs font-medium text-muted-foreground uppercase tracking-wider cursor-pointer hover:text-foreground transition-colors",
                        col.className
                      )}
                      onClick={() => col.field && handleSort(col.field)}
                    >
                      <span className="inline-flex items-center">
                        {col.label}
                        {col.field && <SortIcon field={col.field} />}
                      </span>
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {paginatedLeads.map((lead) => {
                  const cfg = warmthConfig[lead.warmth];
                  return (
                    <tr
                      key={lead.id}
                      onClick={() => setSelectedLead(lead)}
                      className="border-b border-border/50 hover:bg-secondary/20 cursor-pointer transition-colors"
                    >
                      {/* Name */}
                      <td className="py-3.5 px-4">
                        <div className="flex items-center gap-2">
                          <div className="w-8 h-8 rounded-full bg-gradient-to-br from-cyan-500/20 to-blue-500/20 border border-cyan-500/20 flex items-center justify-center text-xs font-semibold text-cyan-400">
                            {lead.firstName[0]}{lead.lastName[0]}
                          </div>
                          <span className="font-medium text-sm">
                            {lead.firstName} {lead.lastName}
                          </span>
                        </div>
                      </td>
                      {/* Company */}
                      <td className="py-3.5 px-4">
                        <div className="flex items-center gap-2">
                          <Building2 className="w-3.5 h-3.5 text-muted-foreground" />
                          <span className="text-sm text-muted-foreground truncate max-w-[160px]">{lead.company}</span>
                        </div>
                      </td>
                      {/* Title */}
                      <td className="py-3.5 px-4">
                        <span className="text-sm text-muted-foreground">{lead.title}</span>
                      </td>
                      {/* Warmth */}
                      <td className="py-3.5 px-4">
                        <Badge className={cn("border", cfg.badgeClass)}>
                          {cfg.label}
                        </Badge>
                      </td>
                      {/* Score */}
                      <td className="py-3.5 px-4">
                        <div className="flex items-center justify-end gap-2">
                          <div className="w-16 h-1.5 bg-secondary rounded-full overflow-hidden">
                            <div
                              className={cn(
                                "h-full rounded-full",
                                lead.score >= 85
                                  ? "bg-red-500"
                                  : lead.score >= 70
                                  ? "bg-orange-500"
                                  : lead.score >= 55
                                  ? "bg-amber-500"
                                  : lead.score >= 40
                                  ? "bg-emerald-500"
                                  : "bg-blue-500"
                              )}
                              style={{ width: `${lead.score}%` }}
                            />
                          </div>
                          <span className="font-mono text-sm font-semibold w-7 text-right">{lead.score}</span>
                        </div>
                      </td>
                      {/* Signals */}
                      <td className="py-3.5 px-4">
                        <div className="flex gap-1 flex-wrap">
                          {lead.signals.slice(0, 2).map((sig) => (
                            <span
                              key={sig.type}
                              className="text-xs px-2 py-0.5 rounded-full bg-secondary/60 text-muted-foreground border border-border/50"
                            >
                              {sig.value}
                            </span>
                          ))}
                          {lead.signals.length > 2 && (
                            <span className="text-xs px-2 py-0.5 rounded-full bg-secondary/40 text-muted-foreground/60">
                              +{lead.signals.length - 2}
                            </span>
                          )}
                        </div>
                      </td>
                      {/* Status */}
                      <td className="py-3.5 px-4">
                        <Badge variant="outline" className={cn("border", statusConfig[lead.status].className)}>
                          {statusConfig[lead.status].label}
                        </Badge>
                      </td>
                      {/* Last Contacted */}
                      <td className="py-3.5 px-4">
                        <span className="text-sm text-muted-foreground">
                          {formatLastContacted(lead.lastContacted)}
                        </span>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="flex items-center justify-between mt-4">
          <p className="text-sm text-muted-foreground">
            Showing {(page - 1) * PAGE_SIZE + 1}-{Math.min(page * PAGE_SIZE, filteredLeads.length)} of {filteredLeads.length}
          </p>
          <div className="flex items-center gap-1">
            <Button
              variant="outline"
              size="icon"
              className="h-8 w-8"
              onClick={() => setPage((p) => Math.max(1, p - 1))}
              disabled={page === 1}
            >
              <ChevronLeft className="w-4 h-4" />
            </Button>
            {Array.from({ length: Math.min(totalPages, 5) }, (_, i) => {
              const p = totalPages <= 5 ? i + 1 : page <= 3 ? i + 1 : page >= totalPages - 2 ? totalPages - 4 + i : page - 2 + i;
              return (
                <Button
                  key={p}
                  variant={page === p ? "default" : "outline"}
                  size="icon"
                  className="h-8 w-8"
                  onClick={() => setPage(p)}
                >
                  {p}
                </Button>
              );
            })}
            <Button
              variant="outline"
              size="icon"
              className="h-8 w-8"
              onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
              disabled={page === totalPages}
            >
              <ChevronRight className="w-4 h-4" />
            </Button>
          </div>
        </div>
      )}

      {/* Lead Detail Modal */}
      {selectedLead && (
        <LeadDetailModal lead={selectedLead} onClose={() => setSelectedLead(null)} />
      )}
    </div>
  );
}

// ─── Lead Detail Modal ────────────────────────────────────────────────────────

function LeadDetailModal({ lead, onClose }: { lead: Lead; onClose: () => void }) {
  const cfg = warmthConfig[lead.warmth];

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm"
      onClick={(e) => e.target === e.currentTarget && onClose()}
    >
      <Card className="w-full max-w-2xl max-h-[85vh] overflow-y-auto border-border/50">
        <CardHeader className="pb-4">
          <div className="flex items-start justify-between">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 rounded-full bg-gradient-to-br from-cyan-500/20 to-blue-500/20 border border-cyan-500/30 flex items-center justify-center text-lg font-bold text-cyan-400">
                {lead.firstName[0]}{lead.lastName[0]}
              </div>
              <div>
                <CardTitle className="text-xl">
                  {lead.firstName} {lead.lastName}
                </CardTitle>
                <p className="text-sm text-muted-foreground">{lead.title} at {lead.company}</p>
              </div>
            </div>
            <Button variant="ghost" size="icon" onClick={onClose} className="flex-shrink-0">
              <X className="w-4 h-4" />
            </Button>
          </div>
          <div className="flex items-center gap-3 mt-4">
            <Badge className={cn("border", cfg.badgeClass)}>
              {cfg.label}
            </Badge>
            <Badge variant="outline" className={cn("border", statusConfig[lead.status].className)}>
              {statusConfig[lead.status].label}
            </Badge>
          </div>
        </CardHeader>

        <CardContent className="space-y-6">
          {/* Score Breakdown */}
          <div>
            <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
              <TrendingUp className="w-4 h-4 text-cyan-400" />
              Composite Score
            </h3>
            <div className="flex items-center gap-3 mb-3">
              <div className="flex-1 h-3 bg-secondary rounded-full overflow-hidden">
                <div
                  className={cn(
                    "h-full rounded-full transition-all",
                    lead.score >= 85
                      ? "bg-gradient-to-r from-red-600 to-red-400"
                      : lead.score >= 70
                      ? "bg-gradient-to-r from-orange-600 to-orange-400"
                      : lead.score >= 55
                      ? "bg-gradient-to-r from-amber-600 to-amber-400"
                      : lead.score >= 40
                      ? "bg-gradient-to-r from-emerald-600 to-emerald-400"
                      : "bg-gradient-to-r from-blue-600 to-blue-400"
                  )}
                  style={{ width: `${lead.score}%` }}
                />
              </div>
              <span className="text-2xl font-display font-bold">{lead.score}</span>
              <span className="text-sm text-muted-foreground">/100</span>
            </div>
            <div className="grid grid-cols-3 gap-3 text-center">
              <div className="p-3 rounded-lg bg-secondary/30">
                <p className="text-lg font-display font-bold text-cyan-400">{Math.floor(lead.score * 0.4)}</p>
                <p className="text-xs text-muted-foreground">Signal Score</p>
              </div>
              <div className="p-3 rounded-lg bg-secondary/30">
                <p className="text-lg font-display font-bold text-amber-400">{Math.floor(lead.score * 0.35)}</p>
                <p className="text-xs text-muted-foreground">Engagement</p>
              </div>
              <div className="p-3 rounded-lg bg-secondary/30">
                <p className="text-lg font-display font-bold text-emerald-400">{Math.floor(lead.score * 0.25)}</p>
                <p className="text-xs text-muted-foreground">Authority</p>
              </div>
            </div>
          </div>

          {/* Contact Info */}
          <div>
            <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
              <Mail className="w-4 h-4 text-cyan-400" />
              Contact Information
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div className="flex items-center gap-3 p-3 rounded-lg bg-secondary/30">
                <Mail className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                <div>
                  <p className="text-xs text-muted-foreground">Email</p>
                  <a href={`mailto:${lead.email}`} className="text-sm text-cyan-400 hover:underline">
                    {lead.email}
                  </a>
                </div>
              </div>
              <div className="flex items-center gap-3 p-3 rounded-lg bg-secondary/30">
                <Phone className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                <div>
                  <p className="text-xs text-muted-foreground">Phone</p>
                  <a href={`tel:${lead.phone}`} className="text-sm text-foreground">
                    {lead.phone}
                  </a>
                </div>
              </div>
              {lead.website && (
                <div className="flex items-center gap-3 p-3 rounded-lg bg-secondary/30">
                  <Globe className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                  <div>
                    <p className="text-xs text-muted-foreground">Website</p>
                    <a href={lead.website} target="_blank" rel="noopener noreferrer" className="text-sm text-cyan-400 hover:underline flex items-center gap-1">
                      {lead.website.replace("https://", "")}
                      <ExternalLink className="w-3 h-3" />
                    </a>
                  </div>
                </div>
              )}
              <div className="flex items-center gap-3 p-3 rounded-lg bg-secondary/30">
                <MapPin className="w-4 h-4 text-muted-foreground flex-shrink-0" />
                <div>
                  <p className="text-xs text-muted-foreground">Location</p>
                  <p className="text-sm text-foreground">{lead.location}</p>
                </div>
              </div>
            </div>
          </div>

          {/* Signals */}
          <div>
            <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
              <Signal className="w-4 h-4 text-cyan-400" />
              Warmth Signals
            </h3>
            <div className="space-y-2">
              {lead.signals.map((sig) => {
                const confColor = sig.confidence >= 90 ? "bg-emerald-500" : sig.confidence >= 80 ? "bg-amber-500" : "bg-blue-500";
                return (
                  <div
                    key={sig.type}
                    className="flex items-center justify-between p-3 rounded-lg bg-secondary/30"
                  >
                    <div className="flex items-center gap-3">
                      <div className={cn("w-1.5 h-6 rounded-full", confColor)} />
                      <span className="text-sm font-medium">{sig.value}</span>
                    </div>
                    <div className="flex items-center gap-2">
                      <div className="w-16 h-1.5 bg-secondary rounded-full overflow-hidden">
                        <div
                          className="h-full bg-cyan-500 rounded-full"
                          style={{ width: `${sig.confidence}%` }}
                        />
                      </div>
                      <span className="text-xs font-mono text-muted-foreground">{sig.confidence}%</span>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Timeline */}
          <div>
            <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
              <Calendar className="w-4 h-4 text-cyan-400" />
              Timeline
            </h3>
            <div className="grid grid-cols-2 gap-3 text-center">
              <div className="p-3 rounded-lg bg-secondary/30">
                <p className="text-xs text-muted-foreground">Last Contacted</p>
                <p className="text-sm font-medium mt-1">
                  {lead.lastContacted
                    ? lead.lastContacted.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" })
                    : "Never"}
                </p>
              </div>
              <div className="p-3 rounded-lg bg-secondary/30">
                <p className="text-xs text-muted-foreground">Discovered</p>
                <p className="text-sm font-medium mt-1">
                  {lead.createdAt.toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" })}
                </p>
              </div>
            </div>
          </div>

          {/* Actions */}
          <div className="flex gap-3 pt-2">
            <Button className="gap-2 flex-1">
              <Mail className="w-4 h-4" />
              Add to Campaign
            </Button>
            <Button variant="outline" className="gap-2 flex-1">
              <Star className="w-4 h-4" />
              Qualify Lead
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}