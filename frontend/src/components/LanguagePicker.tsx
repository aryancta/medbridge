"use client";
import { cn } from "@/lib/utils";
import { LANGUAGES } from "@/lib/languages";

export function LanguagePicker({
  value,
  onChange,
  className,
}: {
  value: string;
  onChange: (lang: string) => void;
  className?: string;
}) {
  return (
    <div className={cn("flex flex-wrap gap-2", className)}>
      {LANGUAGES.map((l) => {
        const active = value === l.code;
        return (
          <button
            key={l.code}
            type="button"
            onClick={() => onChange(l.code)}
            className={cn(
              "inline-flex items-center gap-2 rounded-full px-3.5 py-1.5 text-sm border transition-all",
              active
                ? "bg-primary text-primary-foreground border-primary shadow-sm"
                : "bg-card border-border text-foreground hover:bg-muted"
            )}
            aria-pressed={active}
          >
            <span className="text-base leading-none">{l.flag}</span>
            <span className="font-medium">{l.native}</span>
          </button>
        );
      })}
    </div>
  );
}
