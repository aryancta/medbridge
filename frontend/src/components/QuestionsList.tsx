"use client";
import * as React from "react";
import { ClipboardList, Copy, Printer, Check } from "lucide-react";
import { Button } from "@/components/ui/button";
import { useToast } from "@/components/ui/toast";
import { downloadQuestionsAsHtml } from "@/lib/pdf";

export function QuestionsList({
  title,
  questions,
}: {
  title: string;
  questions: string[];
}) {
  const { toast } = useToast();
  const [checked, setChecked] = React.useState<Record<number, boolean>>({});

  return (
    <div>
      <div className="flex items-center justify-between mb-4 flex-wrap gap-2">
        <div className="flex items-center gap-2">
          <div className="h-8 w-8 rounded-lg bg-accent/15 text-accent flex items-center justify-center">
            <ClipboardList className="h-4 w-4" />
          </div>
          <h3 className="serif text-xl font-semibold">Questions to Ask Your Doctor</h3>
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => {
              navigator.clipboard.writeText(questions.map((q, i) => `${i + 1}. ${q}`).join("\n"));
              toast({ title: "Questions copied to clipboard", variant: "success" });
            }}
          >
            <Copy className="h-4 w-4" /> Copy
          </Button>
          <Button
            variant="outline"
            size="sm"
            onClick={() => downloadQuestionsAsHtml(title, questions)}
          >
            <Printer className="h-4 w-4" /> Print card
          </Button>
        </div>
      </div>
      <div className="grid gap-2.5">
        {questions.map((q, i) => {
          const done = !!checked[i];
          return (
            <button
              key={i}
              type="button"
              onClick={() => setChecked((c) => ({ ...c, [i]: !c[i] }))}
              className={`text-left rounded-xl border bg-card p-4 hover:shadow-sm transition-all ${
                done ? "border-secondary/40 bg-secondary/5" : ""
              }`}
            >
              <div className="flex items-start gap-3">
                <div
                  className={`h-5 w-5 flex-shrink-0 rounded border flex items-center justify-center mt-0.5 ${
                    done
                      ? "bg-secondary border-secondary text-secondary-foreground"
                      : "border-border"
                  }`}
                >
                  {done && <Check className="h-3.5 w-3.5" />}
                </div>
                <span className={`text-sm leading-relaxed ${done ? "line-through text-muted-foreground" : ""}`}>
                  {q}
                </span>
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}
