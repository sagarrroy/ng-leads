"use client";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { BarChart3, TrendingUp, TrendingDown, Users, Mail, MousePointerClick, DollarSign } from "lucide-react";

const mockAnalytics = {
  totalLeads: 1247,
  hotLeads: 89,
  activeCampaigns: 3,
  avgReplyRate: 6.8,
  totalReplies: 234,
  totalSent: 3450,
  pipelineValue: "$47,500",
  avgDealSize: "$3,500",
};

const replyRateData = [
  { month: "Jan", rate: 4.2 },
  { month: "Feb", rate: 5.1 },
  { month: "Mar", rate: 5.8 },
  { month: "Apr", rate: 6.2 },
  { month: "May", rate: 6.5 },
  { month: "Jun", rate: 6.8 },
];

const signalConversionData = [
  { signal: "Gov Contract", conversions: 12, leads: 45, rate: 26.7 },
  { signal: "No Website", conversions: 89, leads: 412, rate: 21.6 },
  { signal: "Funding Round", conversions: 23, leads: 156, rate: 14.7 },
  { signal: "Hiring Surge", conversions: 34, leads: 298, rate: 11.4 },
  { signal: "Strong Reviews", conversions: 56, leads: 523, rate: 10.7 },
  { signal: "Leadership Chg", conversions: 8, leads: 89, rate: 9.0 },
];

const warmthDistribution = [
  { tier: "On Fire", count: 12, color: "bg-red-500" },
  { tier: "Hot", count: 77, color: "bg-orange-500" },
  { tier: "Warm", count: 234, color: "bg-amber-500" },
  { tier: "Cold", count: 512, color: "bg-emerald-500" },
  { tier: "Ice Cold", count: 412, color: "bg-blue-500" },
];

export default function AnalyticsPage() {
  return (
    <div className="p-8 max-w-7xl mx-auto">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-4xl font-display font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
          Analytics
        </h1>
        <p className="text-muted-foreground mt-1">
          Signal-to-conversion intelligence
        </p>
      </div>

      {/* KPI Cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        {[
          { label: "Total Leads", value: mockAnalytics.totalLeads.toLocaleString(), icon: Users, color: "text-cyan-400" },
          { label: "HOT Leads", value: mockAnalytics.hotLeads, icon: TrendingUp, color: "text-orange-400" },
          { label: "Reply Rate", value: `${mockAnalytics.avgReplyRate}%`, icon: MousePointerClick, color: "text-emerald-400" },
          { label: "Pipeline", value: mockAnalytics.pipelineValue, icon: DollarSign, color: "text-purple-400" },
        ].map((kpi) => (
          <Card key={kpi.label} className="border-border/50">
            <CardContent className="pt-6">
              <div className="flex items-center justify-between mb-2">
                <p className="text-xs text-muted-foreground uppercase tracking-wider">{kpi.label}</p>
                <kpi.icon className={`w-4 h-4 ${kpi.color}`} />
              </div>
              <p className="text-3xl font-display font-bold">{kpi.value}</p>
            </CardContent>
          </Card>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
        {/* Reply Rate Trend */}
        <Card className="lg:col-span-2 border-cyan-500/20">
          <CardHeader className="pb-2">
            <div className="flex items-center justify-between">
              <CardTitle className="text-base flex items-center gap-2">
                <TrendingUp className="w-4 h-4 text-cyan-400" />
                Reply Rate Trend
              </CardTitle>
              <Badge variant="outline" className="bg-emerald-500/10 text-emerald-400 border-emerald-500/30">
                +62% from Jan
              </Badge>
            </div>
          </CardHeader>
          <CardContent>
            {/* Simple bar chart using CSS */}
            <div className="flex items-end gap-2 h-48">
              {replyRateData.map((d) => {
                const height = Math.round((d.rate / 8) * 100);
                return (
                  <div key={d.month} className="flex-1 flex flex-col items-center gap-2">
                    <div className="w-full flex flex-col items-center">
                      <span className="text-xs font-mono text-muted-foreground mb-1">{d.rate}%</span>
                      <div
                        className="w-full rounded-t-sm bg-gradient-to-t from-cyan-600 to-cyan-400 transition-all duration-500"
                        style={{ height: `${height}%`, minHeight: "4px" }}
                      />
                    </div>
                    <span className="text-xs text-muted-foreground">{d.month}</span>
                  </div>
                );
              })}
            </div>
          </CardContent>
        </Card>

        {/* Warmth Distribution */}
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-base flex items-center gap-2">
              <BarChart3 className="w-4 h-4 text-cyan-400" />
              Lead Temperature
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {warmthDistribution.map((w) => {
                const pct = Math.round((w.count / 1247) * 100);
                return (
                  <div key={w.tier} className="space-y-1">
                    <div className="flex justify-between text-xs">
                      <span className="text-muted-foreground">{w.tier}</span>
                      <span className="font-mono">{w.count} ({pct}%)</span>
                    </div>
                    <div className="h-1.5 bg-secondary rounded-full overflow-hidden">
                      <div
                        className={`h-full ${w.color} rounded-full transition-all duration-700`}
                        style={{ width: `${pct}%` }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Signal-to-Conversion Table */}
      <Card>
        <CardHeader>
          <CardTitle className="text-base">Signal-to-Conversion</CardTitle>
          <p className="text-sm text-muted-foreground">
            Which signal types drive the most conversions?
          </p>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-border">
                  <th className="text-left py-3 px-4 text-xs font-medium text-muted-foreground uppercase">Signal</th>
                  <th className="text-right py-3 px-4 text-xs font-medium text-muted-foreground uppercase">Leads</th>
                  <th className="text-right py-3 px-4 text-xs font-medium text-muted-foreground uppercase">Conversions</th>
                  <th className="text-right py-3 px-4 text-xs font-medium text-muted-foreground uppercase">Conv. Rate</th>
                  <th className="text-left py-3 px-4 text-xs font-medium text-muted-foreground uppercase">Performance</th>
                </tr>
              </thead>
              <tbody>
                {signalConversionData.map((row) => {
                  const performance = row.rate >= 20 ? "excellent" : row.rate >= 10 ? "good" : "avg";
                  const perfColor = performance === "excellent" ? "text-emerald-400" : performance === "good" ? "text-amber-400" : "text-muted-foreground";
                  const perfBg = performance === "excellent" ? "bg-emerald-500/10" : performance === "good" ? "bg-amber-500/10" : "bg-secondary/50";
                  return (
                    <tr key={row.signal} className="border-b border-border/50 hover:bg-secondary/20 transition-colors">
                      <td className="py-3 px-4">
                        <Badge variant="outline" className="bg-cyan-500/10 text-cyan-400 border-cyan-500/30">
                          {row.signal}
                        </Badge>
                      </td>
                      <td className="py-3 px-4 text-right font-mono text-sm">{row.leads}</td>
                      <td className="py-3 px-4 text-right font-mono text-sm">{row.conversions}</td>
                      <td className="py-3 px-4 text-right">
                        <span className={perfColor + " font-mono font-semibold"}>{row.rate}%</span>
                      </td>
                      <td className="py-3 px-4">
                        <div className={`inline-flex items-center gap-1 px-2 py-1 rounded text-xs ${perfBg} ${perfColor}`}>
                          {performance === "excellent" ? <TrendingUp className="w-3 h-3" /> : performance === "good" ? <TrendingUp className="w-3 h-3" /> : <TrendingDown className="w-3 h-3" />}
                          {performance}
                        </div>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
