"use client";
import * as React from "react";
import { Tooltip, TooltipTrigger, TooltipContent } from "@/components/ui/tooltip";

export function TermTooltip({
  term,
  definition,
  children,
}: {
  term: string;
  definition: string;
  children: React.ReactNode;
}) {
  return (
    <Tooltip>
      <TooltipTrigger asChild>
        <span className="underline decoration-primary/50 decoration-2 underline-offset-2 cursor-help">
          {children}
        </span>
      </TooltipTrigger>
      <TooltipContent>
        <div className="font-semibold mb-0.5">{term}</div>
        <div className="opacity-90 leading-snug">{definition}</div>
      </TooltipContent>
    </Tooltip>
  );
}
