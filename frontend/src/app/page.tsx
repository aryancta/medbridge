"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import {
  ArrowRight,
  CheckCircle2,
  FileText,
  Languages,
  MessageCircle,
  Mic,
  ShieldCheck,
  Sparkles,
  Upload,
  Users,
  HeartHandshake,
  Accessibility,
} from "lucide-react";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";

export default function LandingPage() {
  return (
    <div className="bg-hero-gradient">
      <section className="container mx-auto px-4 pt-12 md:pt-20 pb-16 md:pb-24">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          <div>
            <Badge variant="default" className="mb-5">
              <Sparkles className="h-3.5 w-3.5 mr-1.5" /> Princeton AI Hackathon 2026
            </Badge>
            <h1 className="serif text-4xl md:text-6xl font-semibold leading-[1.08] tracking-tight">
              Understand your medical documents.<br />
              <span className="text-primary">In your language.</span> In plain words.
            </h1>
            <p className="text-lg text-muted-foreground mt-6 max-w-xl">
              36% of US adults struggle to understand their health information.
              MedBridge turns confusing lab results, discharge papers, and prescriptions
              into warm, plain-language briefings — in 8 languages, with voice follow-up,
              color-coded severity, and a shareable caregiver view.
            </p>
            <div className="flex flex-col sm:flex-row gap-3 mt-8">
              <Button asChild size="xl">
                <Link href="/upload">
                  Translate a document <ArrowRight className="h-4 w-4" />
                </Link>
              </Button>
              <Button asChild size="xl" variant="outline">
                <Link href="/upload?sample=sample-lab">Try a sample</Link>
              </Button>
            </div>
            <div className="flex items-center gap-5 mt-8 text-sm text-muted-foreground">
              <div className="flex items-center gap-2">
                <ShieldCheck className="h-4 w-4 text-secondary" /> In-memory processing
              </div>
              <div className="hidden sm:flex items-center gap-2">
                <Languages className="h-4 w-4 text-secondary" /> 8 languages
              </div>
              <div className="hidden sm:flex items-center gap-2">
                <Accessibility className="h-4 w-4 text-secondary" /> 6th-grade reading level
              </div>
            </div>
          </div>

          <HeroAnimation />
        </div>
      </section>

      <section id="how-it-works" className="container mx-auto px-4 py-16 md:py-24">
        <div className="text-center max-w-2xl mx-auto mb-12">
          <Badge variant="secondary" className="mb-3">How it works</Badge>
          <h2 className="serif text-3xl md:text-4xl font-semibold">
            From paper to peace of mind in under a minute.
          </h2>
        </div>

        <div className="grid md:grid-cols-3 gap-6">
          <StepCard
            n="1"
            icon={<Upload className="h-6 w-6" />}
            title="Upload"
            body="Snap a photo or drop a PDF of your lab result, discharge summary, or prescription. Works on mobile and desktop."
          />
          <StepCard
            n="2"
            icon={<FileText className="h-6 w-6" />}
            title="Understand"
            body="Our AI reads the document, explains every term in plain words, and flags what's off with gentle color-coded severity."
          />
          <StepCard
            n="3"
            icon={<MessageCircle className="h-6 w-6" />}
            title="Ask"
            body="Ask voice follow-ups in your language, get auto-generated questions for your doctor, and share a simple caregiver summary."
          />
        </div>
      </section>

      <section className="container mx-auto px-4 py-16 md:py-24">
        <div className="text-center max-w-2xl mx-auto mb-12">
          <Badge className="mb-3">Who it's for</Badge>
          <h2 className="serif text-3xl md:text-4xl font-semibold">
            Built for the moment you're staring at a paper you don't understand.
          </h2>
        </div>
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <AudienceCard
            icon={<Languages className="h-5 w-5" />}
            title="Immigrants & non-native speakers"
            body="Read your own health, in your own language — not a doctor's second language for you."
          />
          <AudienceCard
            icon={<HeartHandshake className="h-5 w-5" />}
            title="Elderly patients"
            body="Large text, simple words, voice answers. No typing required."
          />
          <AudienceCard
            icon={<Users className="h-5 w-5" />}
            title="Caregivers & family"
            body="Generate a one-paragraph 'What's going on with Mom' summary to share with siblings instantly."
          />
          <AudienceCard
            icon={<CheckCircle2 className="h-5 w-5" />}
            title="Anyone overwhelmed"
            body="Even healthcare workers deserve a clear explanation before their own appointment."
          />
        </div>
      </section>

      <section className="container mx-auto px-4 pb-20 md:pb-28">
        <Card className="overflow-hidden border-primary/20">
          <div className="grid md:grid-cols-2">
            <CardContent className="p-8 md:p-12 flex flex-col justify-center">
              <Badge variant="secondary" className="w-fit mb-3">Live demo</Badge>
              <h3 className="serif text-2xl md:text-3xl font-semibold mb-3">
                See MedBridge in action
              </h3>
              <p className="text-muted-foreground mb-6">
                Open a pre-loaded sample lab report, discharge summary, or prescription and
                experience the full briefing — in the language of your choice. No account, no key.
              </p>
              <div className="flex flex-wrap gap-3">
                <Button asChild>
                  <Link href="/upload?sample=sample-lab">Sample lab report</Link>
                </Button>
                <Button asChild variant="outline">
                  <Link href="/upload?sample=sample-discharge">Sample discharge</Link>
                </Button>
                <Button asChild variant="outline">
                  <Link href="/upload?sample=sample-rx">Sample prescription</Link>
                </Button>
              </div>
            </CardContent>
            <div className="bg-muted/50 p-6 md:p-10 flex items-center justify-center">
              <DemoMiniCard />
            </div>
          </div>
        </Card>
      </section>
    </div>
  );
}

function StepCard({
  n,
  icon,
  title,
  body,
}: {
  n: string;
  icon: React.ReactNode;
  title: string;
  body: string;
}) {
  return (
    <Card className="relative overflow-hidden">
      <CardContent className="p-6">
        <div className="absolute right-4 top-2 serif text-[80px] text-primary/10 leading-none select-none">
          {n}
        </div>
        <div className="h-10 w-10 rounded-lg bg-primary/10 text-primary flex items-center justify-center mb-4">
          {icon}
        </div>
        <h3 className="serif text-xl font-semibold mb-1">{title}</h3>
        <p className="text-muted-foreground text-sm leading-relaxed">{body}</p>
      </CardContent>
    </Card>
  );
}

function AudienceCard({
  icon,
  title,
  body,
}: {
  icon: React.ReactNode;
  title: string;
  body: string;
}) {
  return (
    <Card className="h-full hover:shadow-md transition-shadow">
      <CardContent className="p-5">
        <div className="h-9 w-9 rounded-lg bg-secondary/10 text-secondary flex items-center justify-center mb-3">
          {icon}
        </div>
        <h3 className="font-semibold mb-1.5">{title}</h3>
        <p className="text-sm text-muted-foreground leading-relaxed">{body}</p>
      </CardContent>
    </Card>
  );
}

function HeroAnimation() {
  return (
    <div className="relative h-[420px] md:h-[480px]">
      <motion.div
        initial={{ opacity: 0, y: 20, rotate: -2 }}
        animate={{ opacity: 1, y: 0, rotate: -3 }}
        transition={{ duration: 0.8 }}
        className="absolute left-0 top-6 w-[62%] rounded-xl border border-border bg-card shadow-xl p-4 text-[11px] leading-snug font-mono text-muted-foreground"
      >
        <div className="text-[10px] uppercase tracking-widest mb-2 text-primary/80">
          Original document
        </div>
        <div className="space-y-1.5">
          <div>MERCY CITY LAB — PATIENT REPORT</div>
          <div>LDL Cholesterol ........... 160 mg/dL (&lt;100)</div>
          <div>HDL Cholesterol ...........  38 mg/dL (&gt;40)</div>
          <div>Triglycerides ............. 210 mg/dL (&lt;150)</div>
          <div>Hemoglobin A1c ............ 5.9 %   (&lt;5.7)</div>
          <div>Hemoglobin ................ 11.8 g/dL</div>
          <div className="h-20" />
        </div>
      </motion.div>

      <motion.div
        initial={{ opacity: 0, y: 30, rotate: 2 }}
        animate={{ opacity: 1, y: 0, rotate: 3 }}
        transition={{ duration: 0.8, delay: 0.25 }}
        className="absolute right-0 bottom-0 w-[66%] rounded-xl border border-border bg-card shadow-2xl p-5"
      >
        <Badge variant="secondary" className="mb-2">Plain language · 6th grade</Badge>
        <h4 className="serif text-lg font-semibold mb-1.5">Your cholesterol is a bit high.</h4>
        <p className="text-sm text-muted-foreground mb-4">
          Your <span className="underline decoration-primary/40 decoration-2 underline-offset-2">LDL</span> is
          above target and your{" "}
          <span className="underline decoration-primary/40 decoration-2 underline-offset-2">HDL</span> is a
          little low. Small changes to diet and a 20-minute daily walk can help a lot.
        </p>
        <div className="grid grid-cols-2 gap-2">
          <SeverityMini label="LDL" value="160" severity="urgent" />
          <SeverityMini label="HDL" value="38" severity="borderline" />
          <SeverityMini label="A1c" value="5.9%" severity="borderline" />
          <SeverityMini label="Platelets" value="240" severity="normal" />
        </div>
      </motion.div>

      <motion.div
        initial={{ opacity: 0, scale: 0.8 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.6, delay: 0.8 }}
        className="absolute right-4 top-4 rounded-full bg-primary text-primary-foreground shadow-lg px-3 py-1.5 text-xs font-medium flex items-center gap-1.5"
      >
        <Languages className="h-3.5 w-3.5" /> Translated to your language
      </motion.div>

      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ duration: 0.6, delay: 1.2 }}
        className="absolute left-3 bottom-3 rounded-full bg-secondary text-secondary-foreground shadow-lg px-3 py-1.5 text-xs font-medium flex items-center gap-1.5"
      >
        <Mic className="h-3.5 w-3.5" /> Ask follow-ups by voice
      </motion.div>
    </div>
  );
}

function SeverityMini({
  label,
  value,
  severity,
}: {
  label: string;
  value: string;
  severity: "normal" | "borderline" | "urgent";
}) {
  const color =
    severity === "normal"
      ? "bg-[hsl(var(--severity-normal))]/10 text-[hsl(var(--severity-normal))] border-[hsl(var(--severity-normal))]/30"
      : severity === "borderline"
      ? "bg-[hsl(var(--severity-borderline))]/10 text-[hsl(var(--severity-borderline))] border-[hsl(var(--severity-borderline))]/30"
      : "bg-[hsl(var(--severity-urgent))]/10 text-[hsl(var(--severity-urgent))] border-[hsl(var(--severity-urgent))]/30";
  return (
    <div className={`rounded-md border px-2.5 py-1.5 text-xs ${color}`}>
      <div className="font-semibold">{value}</div>
      <div className="opacity-80">{label}</div>
    </div>
  );
}

function DemoMiniCard() {
  return (
    <div className="w-full max-w-md rounded-xl bg-card border border-border shadow-sm p-5">
      <div className="flex items-center justify-between mb-3">
        <div className="text-xs font-semibold text-primary uppercase tracking-wider">
          Briefing · Lipid Panel
        </div>
        <Badge variant="muted">ES · Español</Badge>
      </div>
      <p className="text-sm leading-relaxed text-foreground/90">
        Su colesterol 'malo' (LDL) está más alto de lo recomendado. La buena noticia: sus plaquetas
        y glóbulos blancos están bien. Es una señal para hacer cambios — no para alarmarse.
      </p>
      <div className="mt-4 grid grid-cols-3 gap-2">
        <SeverityMini label="LDL" value="160" severity="urgent" />
        <SeverityMini label="HDL" value="38" severity="borderline" />
        <SeverityMini label="A1c" value="5.9%" severity="borderline" />
      </div>
      <div className="mt-4 text-xs text-muted-foreground flex items-center gap-1.5">
        <MessageCircle className="h-3.5 w-3.5" /> 7 questions ready for your doctor
      </div>
    </div>
  );
}
