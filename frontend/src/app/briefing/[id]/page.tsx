"use client";

import * as React from "react";
import { useParams, useRouter } from "next/navigation";
import Link from "next/link";
import {
  ArrowLeft,
  Download,
  Loader2,
  Globe,
  BadgeCheck,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { api, type Briefing } from "@/lib/api";
import { findLanguage, LANGUAGES } from "@/lib/languages";
import { PlainSummary } from "@/components/PlainSummary";
import { KeyValuesGrid } from "@/components/KeyValuesGrid";
import { QuestionsList } from "@/components/QuestionsList";
import { VoiceQA } from "@/components/VoiceQA";
import { ShareModal } from "@/components/ShareModal";
import { DocumentPreview } from "@/components/DocumentPreview";
import { downloadQuestionsAsHtml } from "@/lib/pdf";
import { useToast } from "@/components/ui/toast";

export default function BriefingPage() {
  const params = useParams<{ id: string }>();
  const router = useRouter();
  const { toast } = useToast();
  const [briefing, setBriefing] = React.useState<Briefing | null>(null);
  const [error, setError] = React.useState<string | null>(null);
  const [switching, setSwitching] = React.useState(false);

  React.useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const b = await api.getBriefing(params.id);
        if (!cancelled) setBriefing(b);
      } catch (e: any) {
        if (!cancelled) setError(e.message);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [params.id]);

  const switchLanguage = async (lang: string) => {
    if (!briefing || lang === briefing.language) return;
    setSwitching(true);
    try {
      const updated = await api.analyze(briefing.document_id, lang);
      router.push(`/briefing/${updated.id}`);
      setBriefing(updated);
    } catch (e: any) {
      toast({ title: "Couldn't switch language", description: e.message, variant: "error" });
    } finally {
      setSwitching(false);
    }
  };

  if (error) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <h2 className="serif text-2xl mb-2">Briefing not found</h2>
        <p className="text-muted-foreground mb-6">{error}</p>
        <Button asChild>
          <Link href="/upload">Upload a document</Link>
        </Button>
      </div>
    );
  }

  if (!briefing) {
    return (
      <div className="container mx-auto px-4 py-24 flex flex-col items-center gap-3 text-muted-foreground">
        <Loader2 className="h-6 w-6 animate-spin" />
        Loading your briefing…
      </div>
    );
  }

  const lang = findLanguage(briefing.language);

  return (
    <div className="bg-hero-gradient min-h-screen" dir={lang.rtl ? "rtl" : "ltr"}>
      <div className="container mx-auto px-4 py-6 md:py-10">
        <div className="flex flex-wrap items-center justify-between gap-3 mb-6">
          <div className="flex items-center gap-3 min-w-0">
            <Button asChild variant="ghost" size="icon">
              <Link href="/upload" aria-label="Back">
                <ArrowLeft className="h-4 w-4" />
              </Link>
            </Button>
            <div className="min-w-0">
              <div className="flex items-center gap-2 text-xs text-muted-foreground">
                <BadgeCheck className="h-3.5 w-3.5 text-primary" />
                Briefing · {docTypeLabel(briefing.doc_type)}
              </div>
              <h1 className="serif text-2xl md:text-3xl font-semibold truncate">
                {briefing.filename || "Your medical briefing"}
              </h1>
            </div>
          </div>
          <div className="flex items-center gap-2 flex-wrap">
            <LanguageSwitch
              current={briefing.language}
              onPick={switchLanguage}
              disabled={switching}
            />
            <ShareModal briefing={briefing} />
            <Button
              variant="outline"
              size="sm"
              onClick={() => downloadQuestionsAsHtml(briefing.filename || "Document", briefing.questions)}
            >
              <Download className="h-4 w-4" /> PDF
            </Button>
          </div>
        </div>

        <div className="grid lg:grid-cols-12 gap-6">
          <div className="lg:col-span-3 order-2 lg:order-1 space-y-6">
            <DocumentPreview briefing={briefing} />
          </div>

          <div className="lg:col-span-6 order-1 lg:order-2 space-y-6">
            <PlainSummary briefing={briefing} />
            <QuestionsList
              title={briefing.filename || "Your document"}
              questions={briefing.questions}
            />
          </div>

          <div className="lg:col-span-3 order-3 space-y-6">
            <KeyValuesGrid briefing={briefing} />
          </div>
        </div>
      </div>

      <VoiceQA briefingId={briefing.id} language={briefing.language} />
    </div>
  );
}

function LanguageSwitch({
  current,
  onPick,
  disabled,
}: {
  current: string;
  onPick: (code: string) => void;
  disabled?: boolean;
}) {
  const [open, setOpen] = React.useState(false);
  const lang = findLanguage(current);
  return (
    <div className="relative">
      <Button
        size="sm"
        variant="outline"
        onClick={() => setOpen((v) => !v)}
        disabled={disabled}
      >
        <Globe className="h-4 w-4" />
        <span>{lang.flag}</span>
        <span>{lang.native}</span>
      </Button>
      {open && (
        <div className="absolute right-0 mt-2 w-56 rounded-xl border bg-card shadow-xl z-20 p-1">
          {LANGUAGES.map((l) => (
            <button
              key={l.code}
              onClick={() => {
                setOpen(false);
                onPick(l.code);
              }}
              className={`w-full text-left px-3 py-2 text-sm rounded-md hover:bg-muted flex items-center gap-2 ${
                l.code === current ? "bg-muted font-medium" : ""
              }`}
            >
              <span className="text-base">{l.flag}</span>
              <span>{l.native}</span>
              <span className="text-xs text-muted-foreground ml-auto">{l.name}</span>
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

function docTypeLabel(t?: string) {
  switch (t) {
    case "lab_report":
      return "Lab report";
    case "discharge":
      return "Discharge summary";
    case "prescription":
      return "Prescription";
    default:
      return "Medical document";
  }
}

