"use client";

import * as React from "react";
import { Suspense } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { Lock, Sparkles } from "lucide-react";
import { Dropzone } from "@/components/Dropzone";
import { LanguagePicker } from "@/components/LanguagePicker";
import { ProcessingOverlay } from "@/components/ProcessingOverlay";
import { SampleDocs } from "@/components/SampleDocs";
import { api } from "@/lib/api";
import { useToast } from "@/components/ui/toast";
import { Badge } from "@/components/ui/badge";

function UploadInner() {
  const router = useRouter();
  const params = useSearchParams();
  const { toast } = useToast();
  const [language, setLanguage] = React.useState<string>("en");
  const [processing, setProcessing] = React.useState(false);

  const preselectedSample = params.get("sample");

  const runSample = React.useCallback(
    async (sampleId: string) => {
      setProcessing(true);
      try {
        const up = await api.loadSample(sampleId, language);
        const briefing = await api.analyze(up.document_id, language);
        router.push(`/briefing/${briefing.id}`);
      } catch (e: any) {
        toast({ title: "Couldn't load sample", description: e.message, variant: "error" });
        setProcessing(false);
      }
    },
    [language, router, toast]
  );

  const runFile = React.useCallback(
    async (file: File) => {
      setProcessing(true);
      try {
        const up = await api.uploadFile(file, language);
        const briefing = await api.analyze(up.document_id, language);
        router.push(`/briefing/${briefing.id}`);
      } catch (e: any) {
        toast({ title: "Upload failed", description: e.message, variant: "error" });
        setProcessing(false);
      }
    },
    [language, router, toast]
  );

  React.useEffect(() => {
    if (preselectedSample) {
      runSample(preselectedSample);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [preselectedSample]);

  return (
    <div className="bg-hero-gradient min-h-screen">
      <div className="container mx-auto px-4 py-10 md:py-14 max-w-4xl">
        <div className="text-center mb-8">
          <Badge variant="default" className="mb-3">
            <Sparkles className="h-3.5 w-3.5 mr-1.5" /> Step 1 of 2
          </Badge>
          <h1 className="serif text-3xl md:text-4xl font-semibold mb-3">
            Upload a document
          </h1>
          <p className="text-muted-foreground">
            Choose your language, then drop in a photo or PDF. We'll do the rest.
          </p>
        </div>

        <div className="rounded-2xl bg-card border p-6 md:p-8 shadow-sm">
          <div className="mb-6">
            <div className="text-xs uppercase tracking-wider text-muted-foreground mb-2 font-semibold">
              Output language
            </div>
            <LanguagePicker value={language} onChange={setLanguage} />
          </div>

          <Dropzone onFile={runFile} disabled={processing} />

          <div className="mt-7">
            <div className="text-xs uppercase tracking-wider text-muted-foreground mb-2 font-semibold">
              Or try a sample document
            </div>
            <SampleDocs onPick={runSample} disabled={processing} />
          </div>

          <div className="mt-6 flex items-center gap-2 text-xs text-muted-foreground">
            <Lock className="h-3.5 w-3.5" />
            Documents are processed in memory for this demo and not shared with third parties.
          </div>
        </div>
      </div>

      <ProcessingOverlay open={processing} language={language} />
    </div>
  );
}

export default function UploadPage() {
  return (
    <Suspense fallback={null}>
      <UploadInner />
    </Suspense>
  );
}
