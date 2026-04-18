"use client";
import * as React from "react";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";
import { TermTooltip } from "@/components/TermTooltip";
import type { Briefing } from "@/lib/api";
import { BookOpenCheck } from "lucide-react";

export function PlainSummary({ briefing }: { briefing: Briefing }) {
  return (
    <Card>
      <CardContent className="p-6 md:p-7">
        <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
          <div className="flex items-center gap-2">
            <div className="h-8 w-8 rounded-lg bg-primary/10 text-primary flex items-center justify-center">
              <BookOpenCheck className="h-4 w-4" />
            </div>
            <div className="text-xs uppercase tracking-wider font-semibold text-primary">
              Plain Language Summary
            </div>
          </div>
          <Badge variant="secondary">Written at {briefing.reading_level}</Badge>
        </div>
        <p className="serif text-lg md:text-xl leading-relaxed text-foreground/90">
          {renderWithTerms(briefing.summary, briefing.glossary)}
        </p>
      </CardContent>
    </Card>
  );
}

function renderWithTerms(
  text: string,
  glossary: { term: string; definition: string }[]
): React.ReactNode {
  if (!glossary?.length) return text;
  let nodes: React.ReactNode[] = [text];
  for (const g of glossary) {
    const out: React.ReactNode[] = [];
    for (const part of nodes) {
      if (typeof part !== "string") {
        out.push(part);
        continue;
      }
      const regex = new RegExp(`(${escapeRegex(g.term)})`, "gi");
      const pieces = part.split(regex);
      for (let i = 0; i < pieces.length; i++) {
        if (i % 2 === 1) {
          out.push(
            <TermTooltip key={`${g.term}-${i}-${Math.random()}`} term={g.term} definition={g.definition}>
              {pieces[i]}
            </TermTooltip>
          );
        } else if (pieces[i]) {
          out.push(pieces[i]);
        }
      }
    }
    nodes = out;
  }
  return nodes;
}

function escapeRegex(s: string) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}
