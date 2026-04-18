import type { Metadata } from "next";
import { Inter, Lora } from "next/font/google";
import { ToastProvider } from "@/components/ui/toast";
import { TooltipProvider } from "@/components/ui/tooltip";
import Header from "@/components/Header";
import "@/styles/globals.css";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter", display: "swap" });
const lora = Lora({ subsets: ["latin"], variable: "--font-lora", display: "swap" });

export const metadata: Metadata = {
  title: "MedBridge — Your medical documents, in your language.",
  description:
    "Turn confusing medical documents into plain-language answers in any language, with AI that cares.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${lora.variable}`}>
      <body className="min-h-screen antialiased">
        <ToastProvider>
          <TooltipProvider delayDuration={200}>
            <Header />
            <main className="min-h-screen">{children}</main>
            <footer className="border-t border-border bg-muted/40">
              <div className="container mx-auto px-4 py-8 flex flex-col md:flex-row items-start md:items-center justify-between gap-2 text-sm text-muted-foreground">
                <div>
                  <span className="font-semibold text-foreground">MedBridge</span> · Built with care at the Princeton AI Hackathon.
                </div>
                <div>© {new Date().getFullYear()} · Not a substitute for medical advice.</div>
              </div>
            </footer>
          </TooltipProvider>
        </ToastProvider>
      </body>
    </html>
  );
}
