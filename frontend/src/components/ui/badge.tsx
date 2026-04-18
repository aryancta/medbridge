import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const badgeVariants = cva(
  "inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium transition-colors",
  {
    variants: {
      variant: {
        default: "bg-primary/10 text-primary",
        secondary: "bg-secondary/10 text-secondary",
        outline: "border border-border text-foreground",
        muted: "bg-muted text-muted-foreground",
        normal: "bg-[hsl(var(--severity-normal))]/15 text-[hsl(var(--severity-normal))]",
        borderline: "bg-[hsl(var(--severity-borderline))]/15 text-[hsl(var(--severity-borderline))]",
        urgent: "bg-[hsl(var(--severity-urgent))]/15 text-[hsl(var(--severity-urgent))]",
      },
    },
    defaultVariants: { variant: "default" },
  }
);

export interface BadgeProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof badgeVariants> {}

export function Badge({ className, variant, ...props }: BadgeProps) {
  return <div className={cn(badgeVariants({ variant }), className)} {...props} />;
}
