"use client";
import * as React from "react";
import { ChevronDown, ChevronUp, FileText } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import type { Briefing } from "@/lib/api";

export function DocumentPreview({ briefing }: { briefing: Briefing }) {
  const [open, setOpen] = React.useState(false);
  return (
    <Card>
      <CardContent className="p-5">
        <div className="flex items-center gap-2 mb-3">
          <div className="h-8 w-8 rounded-lg bg-muted text-muted-foreground flex items-center justify-center">
            <FileText className="h-4 w-4" />
          </div>
          <div>
            <h3 className="font-semibold text-sm">Original document</h3>
            <div className="text-xs text-muted-foreground">{briefing.filename || "Document"}</div>
          </div>
        </div>
        <div className="rounded-lg border bg-muted/30 p-3">
          <pre className="text-[11px] leading-snug whitespace-pre-wrap font-mono text-foreground/80 max-h-[360px] overflow-auto">
            {briefing.extracted_text || "(Preview unavailable)"}
          </pre>
        </div>
        <button
          type="button"
          onClick={() => setOpen((v) => !v)}
          className="mt-3 text-xs font-medium text-primary inline-flex items-center gap-1"
        >
          {open ? (
            <>
              <ChevronUp className="h-3 w-3" /> Hide raw text
            </>
          ) : (
            <>
              <ChevronDown className="h-3 w-3" /> View raw OCR text
            </>
          )}
        </button>
        {open && (
          <div className="mt-2 rounded-lg border bg-card p-3 text-[11px] text-muted-foreground leading-snug max-h-40 overflow-auto">
            {briefing.extracted_text}
          </div>
        )}
      </CardContent>
    </Card>
  );
}
