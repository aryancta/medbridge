"use client";
import * as React from "react";
import { Copy, Mail, Share2 } from "lucide-react";
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
  DialogDescription,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { useToast } from "@/components/ui/toast";
import { api, type Briefing } from "@/lib/api";

export function ShareModal({ briefing }: { briefing: Briefing }) {
  const { toast } = useToast();
  const [open, setOpen] = React.useState(false);
  const [shareUrl, setShareUrl] = React.useState<string>("");

  React.useEffect(() => {
    if (!open || shareUrl) return;
    (async () => {
      try {
        const r = await api.share(briefing.id);
        const full = typeof window !== "undefined" ? `${window.location.origin}${r.url}` : r.url;
        setShareUrl(full);
      } catch (e: any) {
        toast({ title: "Couldn't create share link", description: e.message, variant: "error" });
      }
    })();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild>
        <Button variant="outline" size="sm">
          <Share2 className="h-4 w-4" /> Share
        </Button>
      </DialogTrigger>
      <DialogContent className="max-w-lg">
        <DialogHeader>
          <DialogTitle className="serif text-2xl">Caregiver share</DialogTitle>
          <DialogDescription className="text-muted-foreground text-sm">
            A read-only, simplified view for family — larger fonts, 4th-grade reading level, no account needed.
          </DialogDescription>
        </DialogHeader>

        <div className="rounded-xl border p-4 bg-muted/30 max-h-56 overflow-y-auto">
          <div className="text-xs uppercase tracking-wider text-muted-foreground mb-2">
            Preview
          </div>
          <p className="text-sm leading-relaxed mb-3">{briefing.caregiver_summary}</p>
          <div className="text-xs font-semibold mb-1">Top priorities</div>
          <ol className="list-decimal pl-5 text-sm mb-3 space-y-0.5">
            {briefing.caregiver_priorities.slice(0, 3).map((p, i) => (
              <li key={i}>{p}</li>
            ))}
          </ol>
          <div className="text-xs font-semibold mb-1 text-[hsl(var(--severity-urgent))]">
            Signs to watch for
          </div>
          <ul className="list-disc pl-5 text-sm space-y-0.5">
            {briefing.caregiver_warnings.slice(0, 3).map((w, i) => (
              <li key={i}>{w}</li>
            ))}
          </ul>
        </div>

        <div className="flex items-center gap-2">
          <input
            readOnly
            value={shareUrl || "Generating link..."}
            className="flex-1 rounded-lg border px-3 py-2 text-sm bg-background"
          />
          <Button
            size="sm"
            onClick={() => {
              if (!shareUrl) return;
              navigator.clipboard.writeText(shareUrl);
              toast({ title: "Link copied", variant: "success" });
            }}
          >
            <Copy className="h-4 w-4" /> Copy
          </Button>
          <Button
            size="sm"
            variant="outline"
            asChild
            disabled={!shareUrl}
          >
            <a
              href={shareUrl ? `mailto:?subject=${encodeURIComponent("Quick summary of my medical document")}&body=${encodeURIComponent(shareUrl)}` : "#"}
            >
              <Mail className="h-4 w-4" /> Email
            </a>
          </Button>
        </div>
      </DialogContent>
    </Dialog>
  );
}
