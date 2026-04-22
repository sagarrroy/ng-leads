"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Input } from "@/components/ui/input";
import { Mail, Plus, Pause, Play, Trash2, Settings, BarChart3, Users } from "lucide-react";
import { cn } from "@/lib/utils";

const mockCampaigns = [
  {
    id: "1",
    name: "Austin Plumbers — Website Outreach",
    status: "active",
    leads: 234,
    sent: 156,
    delivered: 152,
    replied: 14,
    replyRate: 9.2,
    warmth: "hot",
    channels: ["email", "linkedin"],
    lastActivity: "2 hours ago",
  },
  {
    id: "2",
    name: "Houston RE Agents — Series A",
    status: "paused",
    leads: 89,
    sent: 89,
    delivered: 84,
    replied: 6,
    replyRate: 7.1,
    warmth: "warm",
    channels: ["email"],
    lastActivity: "1 day ago",
  },
  {
    id: "3",
    name: "DFW Roofers — Review Angle",
    status: "active",
    leads: 412,
    sent: 78,
    delivered: 75,
    replied: 5,
    replyRate: 6.7,
    warmth: "hot",
    channels: ["email", "sms"],
    lastActivity: "3 hours ago",
  },
  {
    id: "4",
    name: "SAT Contractors — Gov Contract",
    status: "draft",
    leads: 67,
    sent: 0,
    delivered: 0,
    replied: 0,
    replyRate: 0,
    warmth: "warm",
    channels: ["email"],
    lastActivity: "Never",
  },
];

const channelIcons: Record<string, string> = {
  email: "bg-blue-500/20 text-blue-400",
  linkedin: "bg-sky-500/20 text-sky-400",
  sms: "bg-green-500/20 text-green-400",
  voicemail: "bg-purple-500/20 text-purple-400",
};

export default function CampaignsPage() {
  const [search, setSearch] = useState("");

  const filtered = mockCampaigns.filter(c =>
    c.name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div className="p-8 max-w-6xl mx-auto">
      {/* Header */}
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-4xl font-display font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
            Campaigns
          </h1>
          <p className="text-muted-foreground mt-1">
            Manage and track your outreach campaigns
          </p>
        </div>
        <Button className="gap-2">
          <Plus className="w-4 h-4" />
          New Campaign
        </Button>
      </div>

      {/* Search */}
      <div className="relative max-w-md mb-6">
        <Mail className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
        <Input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Search campaigns..."
          className="pl-10 bg-secondary/30"
        />
      </div>

      {/* Campaign Cards */}
      <div className="space-y-4">
        {filtered.map((campaign) => (
          <Card key={campaign.id} className="border-border/50 hover:border-cyan-500/30 transition-colors">
            <CardContent className="pt-6">
              <div className="flex items-start justify-between gap-4">
                <div className="flex-1 min-w-0">
                  {/* Title + Status */}
                  <div className="flex items-center gap-3 mb-2">
                    <h3 className="font-semibold text-foreground truncate">{campaign.name}</h3>
                    <Badge
                      variant="outline"
                      className={cn(
                        campaign.status === "active" && "bg-emerald-500/10 text-emerald-400 border-emerald-500/30",
                        campaign.status === "paused" && "bg-amber-500/10 text-amber-400 border-amber-500/30",
                        campaign.status === "draft" && "bg-secondary text-muted-foreground"
                      )}
                    >
                      {campaign.status}
                    </Badge>
                  </div>

                  {/* Channels */}
                  <div className="flex items-center gap-1 mb-3">
                    {campaign.channels.map((ch) => (
                      <span
                        key={ch}
                        className={cn("text-xs px-2 py-0.5 rounded capitalize", channelIcons[ch])}
                      >
                        {ch}
                      </span>
                    ))}
                  </div>

                  {/* Stats */}
                  <div className="flex items-center gap-6 text-sm">
                    <div className="flex items-center gap-1.5">
                      <Users className="w-3.5 h-3.5 text-muted-foreground" />
                      <span className="text-muted-foreground">{campaign.leads} leads</span>
                    </div>
                    <div className="flex items-center gap-1.5">
                      <Mail className="w-3.5 h-3.5 text-muted-foreground" />
                      <span className="text-muted-foreground">{campaign.sent} sent</span>
                    </div>
                    <div className="flex items-center gap-1.5">
                      <BarChart3 className="w-3.5 h-3.5 text-muted-foreground" />
                      <span className={cn("font-mono font-semibold", campaign.replyRate > 7 ? "text-emerald-400" : "text-foreground")}>
                        {campaign.replyRate}% replies
                      </span>
                    </div>
                    <span className="text-xs text-muted-foreground">{campaign.lastActivity}</span>
                  </div>
                </div>

                {/* Progress + Actions */}
                <div className="flex items-center gap-3">
                  {/* Mini funnel */}
                  <div className="hidden sm:flex flex-col gap-1 w-32">
                    <div className="flex justify-between text-xs text-muted-foreground">
                      <span>Sent</span>
                      <span className="font-mono">{campaign.sent}</span>
                    </div>
                    <div className="h-1.5 bg-secondary rounded-full overflow-hidden">
                      <div className="h-full bg-blue-500 rounded-full" style={{ width: "100%" }} />
                    </div>
                    <div className="flex justify-between text-xs text-muted-foreground">
                      <span>Delivered</span>
                      <span className="font-mono">{Math.round((campaign.delivered / campaign.sent) * 100)}%</span>
                    </div>
                    <div className="h-1.5 bg-secondary rounded-full overflow-hidden">
                      <div className="h-full bg-emerald-500 rounded-full" style={{ width: `${Math.round((campaign.delivered / campaign.sent) * 100)}%` }} />
                    </div>
                    <div className="flex justify-between text-xs text-muted-foreground">
                      <span>Replied</span>
                      <span className="font-mono text-emerald-400">{campaign.replied}</span>
                    </div>
                    <div className="h-1.5 bg-secondary rounded-full overflow-hidden">
                      <div className="h-full bg-cyan-500 rounded-full" style={{ width: `${Math.round((campaign.replied / campaign.delivered) * 100)}%` }} />
                    </div>
                  </div>

                  {/* Actions */}
                  <div className="flex flex-col gap-1">
                    <Button variant="ghost" size="icon" className="w-8 h-8">
                      <Settings className="w-3.5 h-3.5" />
                    </Button>
                    {campaign.status === "active" ? (
                      <Button variant="ghost" size="icon" className="w-8 h-8 text-amber-400">
                        <Pause className="w-3.5 h-3.5" />
                      </Button>
                    ) : campaign.status === "paused" ? (
                      <Button variant="ghost" size="icon" className="w-8 h-8 text-emerald-400">
                        <Play className="w-3.5 h-3.5" />
                      </Button>
                    ) : null}
                    <Button variant="ghost" size="icon" className="w-8 h-8 text-muted-foreground hover:text-destructive">
                      <Trash2 className="w-3.5 h-3.5" />
                    </Button>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}

        {filtered.length === 0 && (
          <div className="text-center py-16">
            <Mail className="w-8 h-8 mx-auto mb-3 text-muted-foreground/30" />
            <p className="text-muted-foreground">No campaigns found</p>
            <Button variant="outline" className="mt-4 gap-2">
              <Plus className="w-4 h-4" />
              Create your first campaign
            </Button>
          </div>
        )}
      </div>
    </div>
  );
}
