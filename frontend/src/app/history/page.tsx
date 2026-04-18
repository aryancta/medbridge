"use client";

import * as React from "react";
import Link from "next/link";
import { FileText, Loader2, Plus } from "lucide-react";
import { api, type HistoryItem } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { findLanguage } from "@/lib/languages";

export default function HistoryPage() {
  const [items, setItems] = React.useState<HistoryItem[] | null>(null);
  const [error, setError] = React.useState<string | null>(null);

  React.useEffect(() => {
    (async () => {
      try {
        const r = await api.history();
        setItems(r);
      } catch (e: any) {
        setError(e.message);
      }
    })();
  }, []);

  return (
    <div className="bg-hero-gradient min-h-screen">
      <div className="container mx-auto px-4 py-10 md:py-14 max-w-5xl">
        <div className="flex items-end justify-between flex-wrap gap-3 mb-8">
          <div>
            <h1 className="serif text-3xl md:text-4xl font-semibold mb-1">Your history</h1>
            <p className="text-muted-foreground">Past briefings from this browser session.</p>
          </div>
          <Button asChild>
            <Link href="/upload">
              <Plus className="h-4 w-4" /> New document
            </Link>
          </Button>
        </div>

        {error && (
          <div className="rounded-xl border border-[hsl(var(--severity-urgent))]/30 bg-[hsl(var(--severity-urgent))]/5 p-4 text-sm text-[hsl(var(--severity-urgent))]">
            {error}
          </div>
        )}
        {!items && !error && (
          <div className="flex items-center gap-3 text-muted-foreground py-12 justify-center">
            <Loader2 className="h-5 w-5 animate-spin" /> Loading…
          </div>
        )}
        {items && items.length === 0 && (
          <Card>
            <CardContent className="p-10 text-center">
              <FileText className="h-10 w-10 mx-auto text-muted-foreground mb-4" />
              <h2 className="font-semibold mb-1">No briefings yet</h2>
              <p className="text-sm text-muted-foreground mb-5">
                Upload a document or try a sample to get started.
              </p>
              <div className="flex justify-center gap-3">
                <Button asChild>
                  <Link href="/upload">Upload</Link>
                </Button>
                <Button asChild variant="outline">
                  <Link href="/upload?sample=sample-lab">Try a sample</Link>
                </Button>
              </div>
            </CardContent>
          </Card>
        )}
        {items && items.length > 0 && (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {items.map((b) => {
              const lang = findLanguage(b.language);
              return (
                <Link key={b.id} href={`/briefing/${b.id}`} className="group">
                  <Card className="h-full hover:shadow-md hover:border-primary/30 transition-all">
                    <CardContent className="p-5">
                      <div className="flex items-center justify-between mb-3">
                        <Badge variant="muted">{docLabel(b.doc_type)}</Badge>
                        <span className="text-xs text-muted-foreground">
                          {lang.flag} {lang.native}
                        </span>
                      </div>
                      <h3 className="font-semibold truncate group-hover:text-primary">
                        {b.filename || "Document"}
                      </h3>
                      <p className="text-sm text-muted-foreground line-clamp-3 mt-1.5">
                        {b.summary}
                      </p>
                      <div className="text-[11px] text-muted-foreground mt-3">
                        {new Date(b.created_at).toLocaleString()}
                      </div>
                    </CardContent>
                  </Card>
                </Link>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
}

function docLabel(t: string) {
  switch (t) {
    case "lab_report":
      return "Lab report";
    case "discharge":
      return "Discharge";
    case "prescription":
      return "Prescription";
    default:
      return "Document";
  }
}
