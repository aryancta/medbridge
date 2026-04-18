"use client";

import * as React from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { AlertTriangle, HeartPulse, Loader2 } from "lucide-react";
import { api } from "@/lib/api";
import { findLanguage } from "@/lib/languages";
import { Button } from "@/components/ui/button";

export default function SharePage() {
  const params = useParams<{ token: string }>();
  const [data, setData] = React.useState<{
    caregiver_summary: string;
    priorities: string[];
    warnings: string[];
    language?: string;
  } | null>(null);
  const [error, setError] = React.useState<string | null>(null);

  React.useEffect(() => {
    (async () => {
      try {
        const r = await api.getShare(params.token);
        setData(r);
      } catch (e: any) {
        setError(e.message);
      }
    })();
  }, [params.token]);

  if (error) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <h2 className="serif text-2xl mb-2">This link isn't available</h2>
        <p className="text-muted-foreground mb-6">{error}</p>
        <Button asChild>
          <Link href="/">Back home</Link>
        </Button>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="container mx-auto px-4 py-24 flex flex-col items-center gap-3 text-muted-foreground">
        <Loader2 className="h-6 w-6 animate-spin" />
        Loading…
      </div>
    );
  }

  const lang = findLanguage(data.language || "en");

  return (
    <div className="bg-hero-gradient min-h-screen" dir={lang.rtl ? "rtl" : "ltr"}>
      <div className="container mx-auto px-4 py-10 md:py-16 max-w-2xl">
        <div className="text-center mb-8">
          <div className="inline-flex h-14 w-14 items-center justify-center rounded-2xl bg-primary/10 text-primary mb-4">
            <HeartPulse className="h-7 w-7" />
          </div>
          <h1 className="serif text-3xl md:text-4xl font-semibold mb-2">
            Here's what's happening
          </h1>
          <div className="text-sm text-muted-foreground">
            A simple summary shared with you via MedBridge · {lang.native}
          </div>
        </div>

        <div className="rounded-2xl bg-card border p-6 md:p-8 shadow-sm mb-6">
          <p className="serif text-lg md:text-xl leading-relaxed text-foreground/90">
            {data.caregiver_summary}
          </p>
        </div>

        <div className="rounded-2xl bg-card border p-6 md:p-8 shadow-sm mb-6">
          <h2 className="serif text-xl font-semibold mb-3">Top priorities</h2>
          <ol className="space-y-3">
            {data.priorities.map((p, i) => (
              <li key={i} className="flex items-start gap-3">
                <span className="h-7 w-7 flex-shrink-0 rounded-full bg-secondary/15 text-secondary flex items-center justify-center text-sm font-semibold">
                  {i + 1}
                </span>
                <span className="text-base leading-relaxed pt-0.5">{p}</span>
              </li>
            ))}
          </ol>
        </div>

        <div className="rounded-2xl border-2 border-[hsl(var(--severity-urgent))]/30 bg-[hsl(var(--severity-urgent))]/5 p-6 md:p-8">
          <div className="flex items-center gap-2 mb-3 text-[hsl(var(--severity-urgent))]">
            <AlertTriangle className="h-5 w-5" />
            <h2 className="serif text-xl font-semibold">Signs to watch for</h2>
          </div>
          <ul className="space-y-2.5">
            {data.warnings.map((w, i) => (
              <li key={i} className="flex items-start gap-2 text-base leading-relaxed">
                <span className="h-1.5 w-1.5 rounded-full bg-[hsl(var(--severity-urgent))] mt-2.5 flex-shrink-0" />
                {w}
              </li>
            ))}
          </ul>
        </div>

        <div className="text-center text-xs text-muted-foreground mt-8">
          This summary was created with MedBridge. Not a substitute for medical advice.
        </div>
      </div>
    </div>
  );
}
