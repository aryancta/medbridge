"use client";
import Link from "next/link";
import { HeartPulse } from "lucide-react";
import { Button } from "@/components/ui/button";
import { usePathname } from "next/navigation";
import { cn } from "@/lib/utils";

export default function Header() {
  const pathname = usePathname() || "/";
  const isLanding = pathname === "/";
  return (
    <header className="sticky top-0 z-40 border-b border-border/60 bg-background/80 backdrop-blur-md">
      <div className="container mx-auto px-4 h-16 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2 font-semibold">
          <div className="h-9 w-9 rounded-lg bg-primary/10 text-primary flex items-center justify-center">
            <HeartPulse className="h-5 w-5" />
          </div>
          <span className="serif text-lg">MedBridge</span>
        </Link>
        <nav className="flex items-center gap-1 md:gap-2">
          <Link
            href="/#how-it-works"
            className={cn(
              "px-3 py-2 text-sm text-muted-foreground hover:text-foreground rounded-md",
              !isLanding && "hidden md:inline-flex"
            )}
          >
            How it works
          </Link>
          <Link
            href="/history"
            className="px-3 py-2 text-sm text-muted-foreground hover:text-foreground rounded-md hidden md:inline-flex"
          >
            History
          </Link>
          <Button asChild size="sm">
            <Link href="/upload">Try it now</Link>
          </Button>
        </nav>
      </div>
    </header>
  );
}
