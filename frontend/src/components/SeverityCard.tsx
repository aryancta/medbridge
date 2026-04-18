"use client";
import * as React from "react";
import { AlertTriangle, CheckCircle2, AlertCircle, ChevronDown } from "lucide-react";
import type { KeyValue } from "@/lib/api";
import { cn } from "@/lib/utils";

const STYLES = {
  normal: {
    ring: "border-[hsl(var(--severity-normal))]/30",
    chip: "bg-[hsl(var(--severity-normal))]/10 text-[hsl(var(--severity-normal))]",
    Icon: CheckCircle2,
    label: "Normal",
  },
  borderline: {
    ring: "border-[hsl(var(--severity-borderline))]/30",
    chip: "bg-[hsl(var(--severity-borderline))]/10 text-[hsl(var(--severity-borderline))]",
    Icon: AlertCircle,
    label: "Borderline",
  },
  urgent: {
    ring: "border-[hsl(var(--severity-urgent))]/30",
    chip: "bg-[hsl(var(--severity-urgent))]/10 text-[hsl(var(--severity-urgent))]",
    Icon: AlertTriangle,
    label: "Urgent",
  },
} as const;

export function SeverityCard({ kv }: { kv: KeyValue }) {
  const [open, setOpen] = React.useState(false);
  const s = STYLES[kv.severity] ?? STYLES.normal;
  const Icon = s.Icon;
  const isUrgent = kv.severity === "urgent";
  return (
    <div
      className={cn(
        "relative rounded-xl border bg-card p-4 shadow-sm transition-all",
        s.ring,
        isUrgent && "severity-pulse"
      )}
    >
      <div className="flex items-start justify-between gap-3 mb-2">
        <div>
          <div className="serif text-2xl font-semibold leading-tight">{kv.value}</div>
          <div className="text-sm text-foreground/80 mt-0.5">{kv.term}</div>
          <div className="text-xs text-muted-foreground">ref: {kv.reference_range}</div>
        </div>
        <div
          className={cn(
            "inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs font-medium",
            s.chip
          )}
          aria-label={s.label}
        >
          <Icon className="h-3.5 w-3.5" />
          {s.label}
        </div>
      </div>
      {kv.plain_explanation && (
        <>
          <p
            className={cn(
              "text-sm text-muted-foreground leading-snug",
              !open && "line-clamp-2"
            )}
          >
            {kv.plain_explanation}
          </p>
          <button
            type="button"
            onClick={() => setOpen((v) => !v)}
            className="mt-1.5 text-xs font-medium text-primary inline-flex items-center gap-1"
          >
            {open ? "Show less" : "More detail"}
            <ChevronDown className={cn("h-3 w-3 transition-transform", open && "rotate-180")} />
          </button>
        </>
      )}
    </div>
  );
}
