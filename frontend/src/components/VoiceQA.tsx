"use client";
import * as React from "react";
import { Mic, MicOff, Send, Volume2, X } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { BROWSER_SPEECH_LOCALE, findLanguage } from "@/lib/languages";
import { api } from "@/lib/api";
import { cn } from "@/lib/utils";

type Message = { role: "user" | "assistant"; text: string };

export function VoiceQA({
  briefingId,
  language,
}: {
  briefingId: string;
  language: string;
}) {
  const [open, setOpen] = React.useState(false);
  const [messages, setMessages] = React.useState<Message[]>([]);
  const [input, setInput] = React.useState("");
  const [busy, setBusy] = React.useState(false);
  const [listening, setListening] = React.useState(false);
  const [speechSupported, setSpeechSupported] = React.useState(false);
  const recognitionRef = React.useRef<any>(null);

  React.useEffect(() => {
    const SpeechRecognition =
      (typeof window !== "undefined" &&
        ((window as any).SpeechRecognition || (window as any).webkitSpeechRecognition)) ||
      null;
    setSpeechSupported(!!SpeechRecognition);
  }, []);

  const send = React.useCallback(
    async (question: string) => {
      if (!question.trim()) return;
      setMessages((m) => [...m, { role: "user", text: question }]);
      setInput("");
      setBusy(true);
      try {
        const res = await api.ask(briefingId, question, language);
        setMessages((m) => [...m, { role: "assistant", text: res.answer }]);
        speak(res.answer, language);
      } catch (e: any) {
        setMessages((m) => [
          ...m,
          { role: "assistant", text: "Sorry — I couldn't answer that. Please try again." },
        ]);
      } finally {
        setBusy(false);
      }
    },
    [briefingId, language]
  );

  const toggleListening = React.useCallback(() => {
    const SpeechRecognition: any =
      (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;
    if (!SpeechRecognition) return;
    if (listening) {
      recognitionRef.current?.stop();
      setListening(false);
      return;
    }
    const rec = new SpeechRecognition();
    rec.lang = BROWSER_SPEECH_LOCALE[language] || "en-US";
    rec.continuous = false;
    rec.interimResults = false;
    rec.onresult = (e: any) => {
      const transcript = e.results[0][0].transcript;
      setListening(false);
      send(transcript);
    };
    rec.onerror = () => setListening(false);
    rec.onend = () => setListening(false);
    rec.start();
    recognitionRef.current = rec;
    setListening(true);
  }, [language, listening, send]);

  return (
    <>
      {!open && (
        <button
          onClick={() => setOpen(true)}
          className="fixed bottom-5 right-5 z-30 h-14 w-14 md:h-16 md:w-16 rounded-full bg-primary text-primary-foreground shadow-2xl hover:scale-105 transition-transform flex items-center justify-center"
          aria-label="Ask a question"
        >
          <Mic className="h-6 w-6" />
        </button>
      )}
      {open && (
        <div className="fixed bottom-5 right-5 z-40 w-[95vw] max-w-md rounded-2xl border bg-card shadow-2xl overflow-hidden animate-slide-up">
          <div className="flex items-center justify-between p-4 border-b bg-primary/5">
            <div>
              <div className="font-semibold">Ask MedBridge</div>
              <div className="text-xs text-muted-foreground">
                Grounded in your document · {findLanguage(language).native}
              </div>
            </div>
            <Button size="icon" variant="ghost" onClick={() => setOpen(false)}>
              <X className="h-4 w-4" />
            </Button>
          </div>
          <div className="max-h-[45vh] overflow-y-auto p-4 chat-scroll space-y-3">
            {messages.length === 0 && (
              <div className="text-sm text-muted-foreground">
                Try asking: <em>"What does high LDL mean for me?"</em> or{" "}
                <em>"Should I worry about my A1c?"</em>
              </div>
            )}
            {messages.map((m, i) => (
              <div
                key={i}
                className={cn(
                  "rounded-2xl px-3.5 py-2.5 text-sm max-w-[85%]",
                  m.role === "user"
                    ? "ml-auto bg-primary text-primary-foreground"
                    : "bg-muted text-foreground"
                )}
              >
                {m.text}
                {m.role === "assistant" && (
                  <button
                    onClick={() => speak(m.text, language)}
                    className="ml-2 inline-flex items-center text-xs opacity-70 hover:opacity-100"
                    aria-label="Read aloud"
                  >
                    <Volume2 className="h-3.5 w-3.5" />
                  </button>
                )}
              </div>
            ))}
            {busy && (
              <div className="rounded-2xl px-3.5 py-2.5 text-sm bg-muted w-fit">
                <span className="inline-flex gap-1">
                  <span className="h-1.5 w-1.5 rounded-full bg-foreground/40 animate-pulse" />
                  <span className="h-1.5 w-1.5 rounded-full bg-foreground/40 animate-pulse [animation-delay:0.15s]" />
                  <span className="h-1.5 w-1.5 rounded-full bg-foreground/40 animate-pulse [animation-delay:0.3s]" />
                </span>
              </div>
            )}
          </div>
          <div className="p-3 border-t flex items-end gap-2">
            <Textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && !e.shiftKey) {
                  e.preventDefault();
                  send(input);
                }
              }}
              placeholder="Type a follow-up question..."
              className="min-h-[44px] max-h-32 resize-none"
            />
            {speechSupported && (
              <Button
                type="button"
                size="icon"
                variant={listening ? "destructive" : "outline"}
                onClick={toggleListening}
                aria-label={listening ? "Stop" : "Speak"}
              >
                {listening ? <MicOff className="h-4 w-4" /> : <Mic className="h-4 w-4" />}
              </Button>
            )}
            <Button
              type="button"
              size="icon"
              onClick={() => send(input)}
              disabled={busy || !input.trim()}
              aria-label="Send"
            >
              <Send className="h-4 w-4" />
            </Button>
          </div>
          {listening && (
            <div className="px-4 pb-3 flex items-center gap-2 text-xs text-primary font-medium">
              <span className="relative flex h-2 w-2">
                <span className="absolute inline-flex h-full w-full rounded-full bg-primary opacity-60 animate-ping" />
                <span className="inline-flex h-2 w-2 rounded-full bg-primary" />
              </span>
              Listening…
            </div>
          )}
        </div>
      )}
    </>
  );
}

function speak(text: string, lang: string) {
  if (typeof window === "undefined") return;
  const synth = window.speechSynthesis;
  if (!synth) return;
  try {
    synth.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = BROWSER_SPEECH_LOCALE[lang] || "en-US";
    u.rate = 0.98;
    synth.speak(u);
  } catch {
    // ignore
  }
}
