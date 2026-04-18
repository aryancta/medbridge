"use client";
import { FlaskConical, FileText, Pill } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";

const SAMPLES = [
  {
    id: "sample-lab",
    title: "Lab Report",
    subtitle: "Lipid panel + CBC",
    icon: FlaskConical,
    color: "text-[hsl(var(--severity-urgent))]",
  },
  {
    id: "sample-discharge",
    title: "Discharge Summary",
    subtitle: "After pneumonia",
    icon: FileText,
    color: "text-primary",
  },
  {
    id: "sample-rx",
    title: "Prescription",
    subtitle: "3 medications",
    icon: Pill,
    color: "text-secondary",
  },
];

export function SampleDocs({
  onPick,
  disabled,
}: {
  onPick: (sampleId: string) => void;
  disabled?: boolean;
}) {
  return (
    <div className="grid sm:grid-cols-3 gap-3">
      {SAMPLES.map((s) => {
        const Icon = s.icon;
        return (
          <button
            key={s.id}
            type="button"
            disabled={disabled}
            onClick={() => onPick(s.id)}
            className="text-left disabled:opacity-50"
          >
            <Card className="hover:shadow-md hover:border-primary/30 transition-all h-full">
              <CardContent className="p-4 flex items-center gap-3">
                <div className={`h-10 w-10 rounded-lg bg-muted flex items-center justify-center ${s.color}`}>
                  <Icon className="h-5 w-5" />
                </div>
                <div>
                  <div className="font-medium text-sm">Try a {s.title.toLowerCase()}</div>
                  <div className="text-xs text-muted-foreground">{s.subtitle}</div>
                </div>
              </CardContent>
            </Card>
          </button>
        );
      })}
    </div>
  );
}
