"use client";

import { useState, useRef, useEffect } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Textarea } from "@/components/ui/textarea";
import { cn } from "@/lib/utils";
import {
  Search,
  Loader2,
  Zap,
  ChevronRight,
  Building2,
  MapPin,
  Star,
  Plus,
  X,
  TrendingUp,
} from "lucide-react";

// ─── Types ───────────────────────────────────────────────────────────────────

type WarmthTier = "ON_FIRE" | "HOT" | "WARM" | "COLD" | "ICE_COLD";

interface AgentLog {
  id: string;
  agent: string;
  action: string;
  message: string;
  timestamp: string;
  color: string;
}

interface Lead {
  id: string;
  name: string;
  company: string;
  title: string;
  warmth: WarmthTier;
  score: number;
  topSignals: string[];
  email?: string;
  phone?: string;
  website?: string;
  location?: string;
}

interface ProgressNode {
  label: string;
  status: "pending" | "active" | "done";
}

// ─── Warmth Config ───────────────────────────────────────────────────────────

const warmthConfig: Record<WarmthTier, { label: string; badgeClass: string }> = {
  ON_FIRE: { label: "On Fire", badgeClass: "badge-on-fire" },
  HOT: { label: "Hot", badgeClass: "badge-hot" },
  WARM: { label: "Warm", badgeClass: "badge-warm" },
  COLD: { label: "Cold", badgeClass: "badge-cold" },
  ICE_COLD: { label: "Ice Cold", badgeClass: "badge-ice-cold" },
};

const exampleQueries = [
  "Plumbers in Austin TX",
  "Dentists in Houston TX",
  "Roofers in Dallas TX",
  "HVAC contractors in San Antonio TX",
  "Real estate agents in Fort Worth TX",
];

// ─── Agent Color Mapping ─────────────────────────────────────────────────────

function getAgentColor(agent: string): string {
  const agentLower = agent.toLowerCase();
  if (agentLower.includes("query") || agentLower.includes("channel") || agentLower.includes("selector"))
    return "text-cyan-400";
  if (agentLower.includes("researcher") || agentLower.includes("scrape") || agentLower.includes("search"))
    return "text-blue-400";
  if (agentLower.includes("enrich") || agentLower.includes("verify") || agentLower.includes("hunter"))
    return "text-emerald-400";
  if (agentLower.includes("score") || agentLower.includes("rank") || agentLower.includes("assess"))
    return "text-amber-400";
  if (agentLower.includes("content") || agentLower.includes("generate") || agentLower.includes("write"))
    return "text-purple-400";
  return "text-cyan-400";
}

// ─── Progress Nodes ──────────────────────────────────────────────────────────

const defaultNodes: ProgressNode[] = [
  { label: "Parse Query", status: "pending" },
  { label: "Select Channels", status: "pending" },
  { label: "Scrape Sources", status: "pending" },
  { label: "Enrich Data", status: "pending" },
  { label: "Score Leads", status: "pending" },
];

// Map backend progress values to node index
const PROGRESS_MAP: Record<number, number> = {
  15: 0,   // Parse Query done
  20: 1,   // Channel Select done
  45: 2,   // Scrape done
  65: 3,   // Enrich done
  80: 4,   // Score done
  100: 4,  // All done
};

// ─── Backend → Frontend Lead adapter ─────────────────────────────────────────

function adaptBackendLead(raw: Record<string, unknown>): Lead {
  const warmth = (raw.warmthTier as WarmthTier) ?? "COLD";
  const score = (raw.compositeScore as number) ?? 0;
  const city = (raw.city as string) ?? "";
  const state = (raw.state as string) ?? "";
  const signals = (raw.signals as Array<{ label: string }> | undefined) ?? [];
  const signalLabels = signals.map((s) => s.label).filter(Boolean);

  return {
    id: raw.id as string,
    name: (raw.name as string) ?? "",
    company: (raw.company as string) ?? "",
    title: "",
    warmth,
    score,
    topSignals: signalLabels.length > 0 ? signalLabels : ["Listed on Bing Maps"],
    email: raw.email as string | undefined,
    phone: raw.phone as string | undefined,
    website: raw.website as string | undefined,
    location: city && state ? `${city}, ${state}` : city || state || undefined,
  };
}

// ─── Main Component ──────────────────────────────────────────────────────────

export default function ResearchPage() {
  const [query, setQuery] = useState("");
  const [isRunning, setIsRunning] = useState(false);
  const [logs, setLogs] = useState<AgentLog[]>([]);
  const [leads, setLeads] = useState<Lead[]>([]);
  const [results, setResults] = useState<{ total: number; hot: number; warm: number }>({ total: 0, hot: 0, warm: 0 });
  const [progress, setProgress] = useState<ProgressNode[]>(defaultNodes);
  const [progressPct, setProgressPct] = useState(0);
  const [filterTier, setFilterTier] = useState<WarmthTier | "ALL">("ALL");
  const [sortBy, setSortBy] = useState<"score" | "warmth">("score");
  const [error, setError] = useState<string | null>(null);
  const logsEndRef = useRef<HTMLDivElement>(null);
  const abortRef = useRef<AbortController | null>(null);

  // Auto-scroll logs
  useEffect(() => {
    if (logsEndRef.current) {
      logsEndRef.current.scrollIntoView({ behavior: "smooth", block: "end" });
    }
  }, [logs]);

  // Real SSE stream from FastAPI
  useEffect(() => {
    if (!isRunning) return;

    const controller = new AbortController();
    abortRef.current = controller;

    setLogs([]);
    setLeads([]);
    setResults({ total: 0, hot: 0, warm: 0 });
    setProgress(defaultNodes.map((n) => ({ ...n })));
    setProgressPct(0);
    setError(null);

    const startResearch = async () => {
      try {
        const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8001";
        const response = await fetch(
          `${apiUrl}/api/workflow/research`,
          {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query: query || "Plumbers in Austin TX", limit: 50 }),
            signal: controller.signal,
          }
        );

        if (!response.ok) {
          throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }

        const reader = response.body?.getReader();
        if (!reader) throw new Error("No response body");

        const decoder = new TextDecoder();
        let buffer = "";

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;

          buffer += decoder.decode(value, { stream: true });
          const lines = buffer.split("\n");
          buffer = lines.pop() ?? "";

          for (const line of lines) {
            if (!line.startsWith("data: ")) continue;

            let raw: Record<string, unknown>;
            try {
              raw = JSON.parse(line.slice(6));
            } catch {
              continue;
            }

            const eventType = (raw.type as string) ?? "log";

            if (eventType === "log" || !raw.type) {
              // Agent log event
              const agent = (raw.agent as string) ?? "agent";
              const action = (raw.action as string) ?? "";
              const message = (raw.message as string) ?? "";
              setLogs((prev) => [
                ...prev,
                {
                  id: `${Date.now()}-${prev.length}`,
                  agent,
                  action,
                  message,
                  timestamp: new Date().toLocaleTimeString("en-US", { hour12: false }),
                  color: getAgentColor(agent),
                },
              ]);
            } else if (eventType === "progress") {
              const pct = raw.progress as number;
              setProgressPct(pct);
              const nodeIdx = PROGRESS_MAP[pct];
              if (nodeIdx !== undefined) {
                setProgress((prev) =>
                  prev.map((n, i) =>
                    i < nodeIdx ? ({ ...n, status: "done" as const }) :
                    i === nodeIdx ? ({ ...n, status: "active" as const }) : n
                  )
                );
              }
            } else if (eventType === "results") {
              const rawLeads = (raw.leads as Record<string, unknown>[]) ?? [];
              const adapted = rawLeads.map(adaptBackendLead);
              setLeads(adapted);
              setResults({
                total: (raw.total as number) ?? 0,
                hot: (raw.hot as number) ?? 0,
                warm: (raw.warm as number) ?? 0,
              });
              setProgress((prev) => prev.map((n) => ({ ...n, status: "done" as const })));
              setProgressPct(100);
            } else if (eventType === "done") {
              setIsRunning(false);
              setProgressPct(100);
              setProgress((prev) => prev.map((n) => ({ ...n, status: "done" as const })));
            } else if (eventType === "error") {
              setError((raw.error as string) ?? "Unknown error");
              setIsRunning(false);
            }
          }
        }
      } catch (err) {
        if ((err as Error).name === "AbortError") return;
        setError((err as Error).message ?? "Stream failed");
        setIsRunning(false);
      }
    };

    startResearch();

    return () => {
      controller.abort();
    };
  }, [isRunning, query]);

  const handleStop = () => {
    abortRef.current?.abort();
    setIsRunning(false);
    setProgressPct(100);
    setProgress((prev) => prev.map((n) => ({ ...n, status: "done" as const })));
  };

  const filteredLeads = leads.filter((l) => filterTier === "ALL" || l.warmth === filterTier);

  const sortedLeads = [...filteredLeads].sort((a, b) => {
    if (sortBy === "score") return b.score - a.score;
    const order: Record<WarmthTier, number> = { ON_FIRE: 0, HOT: 1, WARM: 2, COLD: 3, ICE_COLD: 4 };
    return order[a.warmth] - order[b.warmth];
  });

  return (
    <div className="h-full flex flex-col overflow-hidden">
      {/* Page Header */}
      <div className="px-8 pt-8 pb-6 flex-shrink-0">
        <h1 className="text-4xl font-display font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
          Research Runner
        </h1>
        <p className="text-muted-foreground mt-1">
          Natural language lead discovery — watch agents work in real-time
        </p>
      </div>

      {/* Main Content */}
      <div className="flex-1 overflow-hidden px-8 pb-8 grid grid-cols-1 xl:grid-cols-5 gap-6 min-h-0">
        {/* Left: Query + Activity Feed */}
        <div className="xl:col-span-3 flex flex-col gap-6 min-h-0">
          {/* Query Input */}
          <Card className="border-border/50 flex-shrink-0">
            <CardContent className="pt-6 pb-4 space-y-4">
              <div className="flex gap-3">
                <Textarea
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Describe your ideal leads... e.g. 'Plumbers in Austin TX'"
                  className="min-h-[60px] max-h-[120px] bg-secondary/30 resize-none text-base"
                  disabled={isRunning}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" && !e.shiftKey && query.trim()) {
                      e.preventDefault();
                      setIsRunning(true);
                    }
                  }}
                />
                {!isRunning ? (
                  <Button
                    onClick={() => setIsRunning(true)}
                    disabled={!query.trim()}
                    className="gap-2 self-start px-6"
                  >
                    <Zap className="w-4 h-4" />
                    Start Research
                  </Button>
                ) : (
                  <Button
                    onClick={handleStop}
                    variant="outline"
                    className="gap-2 self-start px-6 text-muted-foreground border-red-500/30 hover:text-red-400 hover:border-red-500/50"
                  >
                    <X className="w-4 h-4" />
                    Stop
                  </Button>
                )}
              </div>

              {/* Example Queries */}
              {!isRunning && (
                <div className="flex flex-wrap gap-2">
                  <span className="text-xs text-muted-foreground py-1">Try:</span>
                  {exampleQueries.map((eq) => (
                    <button
                      key={eq}
                      onClick={() => setQuery(eq)}
                      className="text-xs px-3 py-1 rounded-full bg-secondary/40 hover:bg-secondary/60 border border-border/50 hover:border-cyan-500/30 text-muted-foreground hover:text-foreground transition-all"
                    >
                      {eq}
                    </button>
                  ))}
                </div>
              )}
            </CardContent>
          </Card>

          {/* Progress Bar */}
          {(isRunning || results.total > 0) && (
            <Card className="border-cyan-500/20 flex-shrink-0">
              <CardContent className="pt-5 pb-4">
                <div className="flex items-center justify-between mb-3">
                  <span className="text-sm font-medium text-cyan-400">
                    {isRunning ? "Research in Progress" : "Research Complete"}
                  </span>
                  <span className="text-xs font-mono text-muted-foreground">{progressPct}%</span>
                </div>
                <div className="h-2 bg-secondary rounded-full overflow-hidden mb-3">
                  <div
                    className="h-full bg-gradient-to-r from-cyan-500 to-blue-500 rounded-full transition-all duration-500"
                    style={{ width: `${progressPct}%` }}
                  />
                </div>
                <div className="flex gap-1.5 flex-wrap">
                  {progress.map((node) => (
                    <div key={node.label} className="flex items-center gap-1.5">
                      {node.status === "done" ? (
                        <div className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
                      ) : node.status === "active" ? (
                        <div className="w-2.5 h-2.5 rounded-full bg-cyan-500 animate-pulse" />
                      ) : (
                        <div className="w-2.5 h-2.5 rounded-full bg-secondary" />
                      )}
                      <span
                        className={cn(
                          "text-xs",
                          node.status === "done"
                            ? "text-emerald-400"
                            : node.status === "active"
                            ? "text-cyan-400"
                            : "text-muted-foreground"
                        )}
                      >
                        {node.label}
                      </span>
                      <ChevronRight className="w-3 h-3 text-muted-foreground/50" />
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          )}

          {/* Agent Activity Feed */}
          <Card className="border-border/50 flex-1 flex flex-col min-h-0">
            <CardHeader className="pb-3 flex-shrink-0">
              <CardTitle className="text-base flex items-center gap-2">
                <div className={cn("w-2 h-2 rounded-full", isRunning ? "bg-cyan-500 animate-pulse" : "bg-muted")} />
                Agent Activity Feed
                <span className="text-xs text-muted-foreground font-normal ml-2 font-mono">
                  {logs.length} events
                </span>
              </CardTitle>
            </CardHeader>
            <CardContent className="flex-1 min-h-0 overflow-y-auto pb-4">
              {logs.length === 0 && !isRunning ? (
                <div className="flex flex-col items-center justify-center h-full py-16 text-center">
                  <Search className="w-10 h-10 text-muted-foreground/20 mb-3" />
                  <p className="text-muted-foreground text-sm">Enter a query and press Enter to begin research</p>
                  <p className="text-muted-foreground/50 text-xs mt-1">Agents will stream their activity here</p>
                </div>
              ) : (
                <div className="space-y-1.5">
                  {logs.map((log) => (
                    <div
                      key={log.id}
                      className="flex gap-3 py-1.5 px-3 rounded-lg hover:bg-secondary/20 transition-colors font-mono text-xs"
                    >
                      <span className="text-muted-foreground/40 flex-shrink-0 w-16">{log.timestamp}</span>
                      <span className={cn("flex-shrink-0 w-28 font-semibold", log.color)}>{log.agent}</span>
                      <span className="text-muted-foreground/50 flex-shrink-0 w-16">{log.action}</span>
                      <span className="text-foreground/80 flex-1 break-words">{log.message}</span>
                    </div>
                  ))}
                  {isRunning && (
                    <div className="flex items-center gap-2 py-2 px-3">
                      <Loader2 className="w-3 h-3 animate-spin text-cyan-400" />
                      <span className="text-xs text-muted-foreground font-mono">Agents working...</span>
                    </div>
                  )}
                  <div ref={logsEndRef} />
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Right: Results Panel */}
        <div className="xl:col-span-2 flex flex-col gap-4 min-h-0">
          {/* Results Summary */}
          {(results.total > 0 || isRunning) && (
            <Card className="border-border/50 flex-shrink-0">
              <CardContent className="pt-5 pb-4">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-sm font-semibold">Results</h3>
                  {isRunning && <Loader2 className="w-3 h-3 animate-spin text-cyan-400" />}
                </div>
                <div className="grid grid-cols-3 gap-3">
                  <div className="text-center">
                    <p className="text-2xl font-display font-bold text-foreground">{results.total}</p>
                    <p className="text-xs text-muted-foreground">Total</p>
                  </div>
                  <div className="text-center">
                    <p className="text-2xl font-display font-bold text-orange-400">{results.hot}</p>
                    <p className="text-xs text-muted-foreground">HOT</p>
                  </div>
                  <div className="text-center">
                    <p className="text-2xl font-display font-bold text-amber-400">{results.warm}</p>
                    <p className="text-xs text-muted-foreground">WARM</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          )}

          {/* Filter + Sort Controls */}
          {leads.length > 0 && (
            <div className="flex gap-2 items-center flex-shrink-0">
              <div className="flex gap-1 flex-wrap">
                {(["ALL", "ON_FIRE", "HOT", "WARM", "COLD", "ICE_COLD"] as const).map((tier) => (
                  <button
                    key={tier}
                    onClick={() => setFilterTier(tier)}
                    className={cn(
                      "px-2 py-1 rounded text-xs font-medium transition-all",
                      filterTier === tier
                        ? "bg-cyan-500/20 text-cyan-400 border border-cyan-500/30"
                        : "text-muted-foreground hover:text-foreground bg-secondary/30"
                    )}
                  >
                    {tier === "ALL" ? "All" : tier.replace("_", " ")}
                    {tier !== "ALL" && (
                      <span className="ml-1 opacity-60">
                        ({leads.filter((l) => l.warmth === tier).length})
                      </span>
                    )}
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Sort Controls */}
          {leads.length > 0 && (
            <div className="flex gap-2 flex-shrink-0">
              <button
                onClick={() => setSortBy("score")}
                className={cn(
                  "flex items-center gap-1 px-3 py-1.5 rounded-lg text-xs font-medium transition-all",
                  sortBy === "score"
                    ? "bg-cyan-500/10 text-cyan-400 border border-cyan-500/30"
                    : "bg-secondary/30 text-muted-foreground hover:text-foreground"
                )}
              >
                <TrendingUp className="w-3 h-3" />
                Score
              </button>
              <button
                onClick={() => setSortBy("warmth")}
                className={cn(
                  "flex items-center gap-1 px-3 py-1.5 rounded-lg text-xs font-medium transition-all",
                  sortBy === "warmth"
                    ? "bg-cyan-500/10 text-cyan-400 border border-cyan-500/30"
                    : "bg-secondary/30 text-muted-foreground hover:text-foreground"
                )}
              >
                <Star className="w-3 h-3" />
                Warmth
              </button>
            </div>
          )}

          {/* Lead Cards */}
          <div className="flex-1 overflow-y-auto space-y-3 pb-4">
            {sortedLeads.length === 0 && !isRunning && results.total === 0 ? (
              <Card className="border-border/50">
                <CardContent className="py-12 text-center">
                  <Building2 className="w-8 h-8 mx-auto mb-3 text-muted-foreground/20" />
                  <p className="text-muted-foreground text-sm">No leads yet</p>
                  <p className="text-muted-foreground/50 text-xs mt-1">
                    Start a research query to discover leads
                  </p>
                </CardContent>
              </Card>
            ) : (
              sortedLeads.map((lead) => (
                <LeadCard key={lead.id} lead={lead} />
              ))
            )}
          </div>
        </div>
      </div>

      {/* Error Display */}
      {error && (
        <div className="fixed bottom-4 right-4 bg-destructive/10 border border-destructive/30 text-destructive px-4 py-3 rounded-lg text-sm max-w-sm">
          {error}
        </div>
      )}
    </div>
  );
}

// ─── Lead Card Sub-component ──────────────────────────────────────────────────

function LeadCard({ lead }: { lead: Lead }) {
  const cfg = warmthConfig[lead.warmth];

  return (
    <Card className="border-border/50 hover:border-cyan-500/30 transition-all duration-200 group">
      <CardContent className="pt-4 pb-4">
        <div className="flex items-start justify-between gap-3 mb-3">
          <div className="min-w-0">
            <h4 className="font-semibold text-sm text-foreground truncate">{lead.name}</h4>
            <p className="text-xs text-muted-foreground truncate">{lead.company}</p>
          </div>
          <Badge className={cfg.badgeClass} variant="hot">
            {cfg.label}
          </Badge>
        </div>

        {/* Score */}
        <div className="flex items-center gap-2 mb-3">
          <div className="flex-1 h-1.5 bg-secondary rounded-full overflow-hidden">
            <div
              className={cn(
                "h-full rounded-full transition-all",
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
          <span className="text-xs font-mono font-semibold text-foreground">{lead.score}</span>
        </div>

        {/* Signals */}
        <div className="flex flex-wrap gap-1 mb-3">
          {lead.topSignals.map((signal) => (
            <span
              key={signal}
              className="text-xs px-2 py-0.5 rounded-full bg-secondary/60 text-muted-foreground border border-border/50"
            >
              {signal}
            </span>
          ))}
        </div>

        {/* Meta + Actions */}
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2 text-xs text-muted-foreground">
            {lead.location && (
              <>
                <MapPin className="w-3 h-3" />
                <span>{lead.location}</span>
              </>
            )}
          </div>
          <Button size="sm" variant="ghost" className="gap-1.5 text-xs h-7 opacity-0 group-hover:opacity-100 transition-opacity">
            <Plus className="w-3 h-3" />
            Add
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}
