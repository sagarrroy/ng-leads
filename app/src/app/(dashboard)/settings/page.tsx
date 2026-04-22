"use client";

import { useState } from "react";
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { Settings, Key, Mail, Zap, Globe, Shield, Check, Loader2 } from "lucide-react";

export default function SettingsPage() {
  const [activeTab, setActiveTab] = useState("smtp");

  const tabs = [
    { id: "smtp", label: "SMTP", icon: Mail },
    { id: "api", label: "API Keys", icon: Key },
    { id: "style", label: "Content Style", icon: Zap },
    { id: "domains", label: "Sending Domains", icon: Globe },
    { id: "compliance", label: "Compliance", icon: Shield },
  ];

  return (
    <div className="p-8 max-w-4xl mx-auto">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-4xl font-display font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
          Settings
        </h1>
        <p className="text-muted-foreground mt-1">
          Configure your lead generation platform
        </p>
      </div>

      {/* Tabs */}
      <div className="flex gap-1 p-1 bg-secondary/30 rounded-xl mb-8 w-fit">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-all ${
              activeTab === tab.id
                ? "bg-primary/10 text-primary shadow-sm"
                : "text-muted-foreground hover:text-foreground"
            }`}
          >
            <tab.icon className="w-4 h-4" />
            {tab.label}
          </button>
        ))}
      </div>

      {/* SMTP Tab */}
      {activeTab === "smtp" && (
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle className="text-lg">SMTP Configuration</CardTitle>
              <CardDescription>Connect your email sending infrastructure</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="text-sm font-medium block mb-1.5">SMTP Host</label>
                  <Input placeholder="smtp.example.com" className="bg-secondary/30" />
                </div>
                <div>
                  <label className="text-sm font-medium block mb-1.5">Port</label>
                  <Input placeholder="587" defaultValue="587" className="bg-secondary/30" />
                </div>
                <div>
                  <label className="text-sm font-medium block mb-1.5">Username</label>
                  <Input placeholder="user@example.com" className="bg-secondary/30" />
                </div>
                <div>
                  <label className="text-sm font-medium block mb-1.5">Password</label>
                  <Input type="password" placeholder="••••••••" className="bg-secondary/30" />
                </div>
              </div>
              <div>
                <label className="text-sm font-medium block mb-1.5">From Name</label>
                <Input placeholder="Your Name" className="bg-secondary/30 max-w-sm" />
              </div>
              <div>
                <label className="text-sm font-medium block mb-1.5">From Email</label>
                <Input placeholder="outreach@yourdomain.com" className="bg-secondary/30 max-w-sm" />
              </div>
              <div className="flex items-center gap-3 pt-2">
                <Button>Save SMTP Settings</Button>
                <Button variant="outline" className="gap-2">
                  <Zap className="w-4 h-4" />
                  Send Test Email
                </Button>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="text-lg">Recommended SMTP Providers</CardTitle>
              <CardDescription>These providers support cold email sending with warmup</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                {[
                  { name: "Resend", price: "Free 3K/mo", best: true },
                  { name: "Postmark", price: "$15/mo", best: false },
                  { name: "AWS SES", price: "$0.10/1K", best: false },
                ].map((provider) => (
                  <div key={provider.name} className="p-4 rounded-lg bg-secondary/30 border border-border flex items-center justify-between">
                    <div>
                      <p className="font-medium text-sm">{provider.name}</p>
                      <p className="text-xs text-muted-foreground">{provider.price}</p>
                    </div>
                    {provider.best && (
                      <Badge className="bg-cyan-500/10 text-cyan-400 border-cyan-500/30 text-xs">
                        Recommended
                      </Badge>
                    )}
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      {/* API Keys Tab */}
      {activeTab === "api" && (
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">API Keys</CardTitle>
            <CardDescription>Configure your AI and data provider API keys</CardDescription>
          </CardHeader>
          <CardContent className="space-y-6">
            {[
              { name: "Claude (Anthropic)", key: "ANTHROPIC_API_KEY", desc: "For content generation and deep research" },
              { name: "Groq", key: "GROQ_API_KEY", desc: "For fast scoring and bulk processing" },
              { name: "Hunter.io", key: "HUNTER_API_KEY", desc: "For email finding and verification" },
              { name: "RocketReach", key: "ROCKETREACH_API_KEY", desc: "For contact data enrichment" },
            ].map((api) => (
              <div key={api.key} className="flex items-start justify-between gap-4 pb-4 border-b border-border last:border-0 last:pb-0">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-1">
                    <p className="font-medium text-sm">{api.name}</p>
                    <Badge variant="outline" className="text-xs font-mono text-muted-foreground">{api.key}</Badge>
                  </div>
                  <p className="text-sm text-muted-foreground">{api.desc}</p>
                </div>
                <div className="flex items-center gap-2">
                  <Input type="password" placeholder="sk-..." className="w-64 bg-secondary/30" />
                  <Button variant="ghost" size="icon">
                    <Check className="w-4 h-4 text-emerald-400" />
                  </Button>
                </div>
              </div>
            ))}
          </CardContent>
        </Card>
      )}

      {/* Content Style Tab */}
      {activeTab === "style" && (
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">Content Style Training</CardTitle>
            <CardDescription>Teach the AI your writing voice. Submit 3-5 example emails.</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-3 gap-3">
              {["Formal", "Casual", "Friendly"].map((tone) => (
                <button
                  key={tone}
                  className="p-4 rounded-lg border border-border bg-secondary/30 hover:border-cyan-500/50 hover:bg-cyan-500/5 transition-all text-center"
                >
                  <p className="font-medium text-sm">{tone}</p>
                </button>
              ))}
            </div>
            <div>
              <label className="text-sm font-medium block mb-1.5">Email Samples</label>
              <textarea
                placeholder="Paste 3-5 example emails that represent your writing style. The AI will learn your voice, tone, and patterns."
                className="w-full h-48 rounded-lg border border-border bg-input px-3 py-2 text-sm placeholder:text-muted-foreground/50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring resize-none"
              />
            </div>
            <Button className="gap-2">
              <Zap className="w-4 h-4" />
              Train Style Profile
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Domains Tab */}
      {activeTab === "domains" && (
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">Sending Domains</CardTitle>
            <CardDescription>Manage domains used for cold email sending. Each domain needs warmup before use.</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {[
                { domain: "outreach.kloud.io", status: "warmed", age: "45 days", dailyLimit: 150, sending: 87 },
                { domain: "mail.kloud.io", status: "warmed", age: "30 days", dailyLimit: 100, sending: 52 },
                { domain: "send.kloud.io", status: "warming", age: "8 days", dailyLimit: 25, sending: 18 },
              ].map((d) => (
                <div key={d.domain} className="flex items-center justify-between p-4 rounded-lg bg-secondary/30 border border-border">
                  <div>
                    <p className="font-mono text-sm font-medium">{d.domain}</p>
                    <p className="text-xs text-muted-foreground mt-0.5">{d.age} old</p>
                  </div>
                  <div className="flex items-center gap-4">
                    <div className="text-right">
                      <p className="text-xs text-muted-foreground">Daily Limit: {d.dailyLimit}</p>
                      <div className="flex items-center gap-2 mt-1">
                        <div className="w-20 h-1.5 bg-secondary rounded-full overflow-hidden">
                          <div className="h-full bg-cyan-500 rounded-full" style={{ width: `${Math.round((d.sending / d.dailyLimit) * 100)}%` }} />
                        </div>
                        <span className="text-xs font-mono text-muted-foreground">{d.sending}/{d.dailyLimit}</span>
                      </div>
                    </div>
                    <Badge
                      variant="outline"
                      className={
                        d.status === "warmed"
                          ? "bg-emerald-500/10 text-emerald-400 border-emerald-500/30"
                          : "bg-amber-500/10 text-amber-400 border-amber-500/30"
                      }
                    >
                      {d.status}
                    </Badge>
                  </div>
                </div>
              ))}
            </div>
            <Button variant="outline" className="mt-4 gap-2">
              <Zap className="w-4 h-4" />
              Add Sending Domain
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Compliance Tab */}
      {activeTab === "compliance" && (
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">Legal & Compliance</CardTitle>
            <CardDescription>Built-in compliance features for cold outreach</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            {[
              { label: "CAN-SPAM Footer", desc: "Physical address auto-inserted in every email", enabled: true },
              { label: "Unsubscribe Link", desc: "One-click unsubscribe in every email", enabled: true },
              { label: "Reply Tracking", desc: "In-Reply-To header matching", enabled: true },
              { label: "Bounce Suppression", desc: "Auto-suppress bounced emails", enabled: true },
              { label: "TCPA SMS Consent", desc: "Require consent form before SMS outreach", enabled: true },
            ].map((item) => (
              <div key={item.label} className="flex items-center justify-between py-3 border-b border-border/50 last:border-0">
                <div>
                  <p className="font-medium text-sm">{item.label}</p>
                  <p className="text-sm text-muted-foreground">{item.desc}</p>
                </div>
                <Badge className={item.enabled ? "bg-emerald-500/10 text-emerald-400 border-emerald-500/30" : "bg-secondary text-muted-foreground"}>
                  {item.enabled ? "Enabled" : "Disabled"}
                </Badge>
              </div>
            ))}
          </CardContent>
        </Card>
      )}
    </div>
  );
}
