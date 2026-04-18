"use client";
import type { Briefing } from "@/lib/api";
import { SeverityCard } from "@/components/SeverityCard";
import { Activity } from "lucide-react";

export function KeyValuesGrid({ briefing }: { briefing: Briefing }) {
  if (!briefing.key_values?.length) {
    return null;
  }
  return (
    <div>
      <div className="flex items-center gap-2 mb-3">
        <div className="h-8 w-8 rounded-lg bg-secondary/10 text-secondary flex items-center justify-center">
          <Activity className="h-4 w-4" />
        </div>
        <h3 className="serif text-lg font-semibold">Key Values</h3>
      </div>
      <div className="grid gap-3">
        {briefing.key_values.map((kv, i) => (
          <SeverityCard key={`${kv.term}-${i}`} kv={kv} />
        ))}
      </div>
    </div>
  );
}
