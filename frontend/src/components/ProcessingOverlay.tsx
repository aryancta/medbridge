"use client";
import * as React from "react";
import { Check, Loader2 } from "lucide-react";
import { findLanguage } from "@/lib/languages";
import { Progress } from "@/components/ui/progress";

export function ProcessingOverlay({
  open,
  language,
}: {
  open: boolean;
  language: string;
}) {
  const [step, setStep] = React.useState(0);
  const steps = [
    "Reading the document",
    "Identifying medical terms",
    `Translating to ${findLanguage(language).native}`,
    "Finding important values",
    "Preparing your briefing",
  ];

  React.useEffect(() => {
    if (!open) {
      setStep(0);
      return;
    }
    const iv = setInterval(() => {
      setStep((s) => Math.min(s + 1, steps.length - 1));
    }, 900);
    return () => clearInterval(iv);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, language]);

  if (!open) return null;

  const pct = ((step + 1) / steps.length) * 100;

  return (
    <div className="fixed inset-0 z-50 bg-black/40 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="w-full max-w-md rounded-2xl bg-card shadow-2xl p-6 border">
        <div className="text-center mb-5">
          <div className="text-xs uppercase tracking-wider text-primary font-semibold mb-1">
            Processing
          </div>
          <h3 className="serif text-2xl">Preparing your briefing</h3>
        </div>
        <Progress value={pct} className="mb-5" />
        <ul className="space-y-2.5">
          {steps.map((s, i) => {
            const done = i < step;
            const active = i === step;
            return (
              <li
                key={s}
                className={`flex items-center gap-3 text-sm ${
                  done
                    ? "text-muted-foreground"
                    : active
                    ? "text-foreground font-medium"
                    : "text-muted-foreground/70"
                }`}
              >
                <span className="w-5 inline-flex justify-center">
                  {done ? (
                    <Check className="h-4 w-4 text-[hsl(var(--severity-normal))]" />
                  ) : active ? (
                    <Loader2 className="h-4 w-4 animate-spin text-primary" />
                  ) : (
                    <span className="h-1.5 w-1.5 rounded-full bg-muted-foreground/30" />
                  )}
                </span>
                {s}
              </li>
            );
          })}
        </ul>
      </div>
    </div>
  );
}
