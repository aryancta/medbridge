import { getSessionId } from "./session";

export type KeyValue = {
  term: string;
  value: string;
  reference_range: string;
  severity: "normal" | "borderline" | "urgent";
  plain_explanation: string;
};

export type GlossaryItem = { term: string; definition: string };

export type Briefing = {
  id: string;
  document_id: string;
  language: string;
  summary: string;
  glossary: GlossaryItem[];
  key_values: KeyValue[];
  questions: string[];
  caregiver_summary: string;
  caregiver_priorities: string[];
  caregiver_warnings: string[];
  reading_level: string;
  original_image_url?: string;
  filename?: string;
  doc_type?: string;
  extracted_text?: string;
  created_at?: string;
};

export type SampleDoc = {
  id: string;
  title: string;
  type: string;
  thumbnail_url: string;
  description: string;
};

export type HistoryItem = {
  id: string;
  document_id: string;
  language: string;
  summary: string;
  doc_type: string;
  filename: string;
  created_at: string;
};

async function j<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      "session-id": getSessionId(),
      ...(init?.headers || {}),
    },
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`${res.status}: ${text || res.statusText}`);
  }
  return res.json();
}

export const api = {
  async uploadFile(file: File, language: string) {
    const fd = new FormData();
    fd.append("file", file);
    fd.append("language", language);
    fd.append("session_id", getSessionId());
    const res = await fetch("/api/upload", { method: "POST", body: fd });
    if (!res.ok) throw new Error(`Upload failed: ${res.status}`);
    return res.json() as Promise<{
      document_id: string;
      extracted_text: string;
      language: string;
      doc_type: string;
      filename: string;
    }>;
  },

  async loadSample(sampleId: string, language: string) {
    const res = await fetch(
      `/api/samples/${sampleId}/load?language=${language}&session_id=${encodeURIComponent(getSessionId())}`,
      { method: "POST" }
    );
    if (!res.ok) throw new Error("Failed to load sample");
    return res.json() as Promise<{
      document_id: string;
      extracted_text: string;
      language: string;
      doc_type: string;
      filename: string;
    }>;
  },

  analyze(documentId: string, language: string) {
    return j<Briefing>("/api/analyze", {
      method: "POST",
      body: JSON.stringify({ document_id: documentId, language }),
    });
  },

  getBriefing(id: string) {
    return j<Briefing>(`/api/briefing/${id}`);
  },

  ask(briefingId: string, question: string, language: string) {
    return j<{ answer: string }>("/api/qa", {
      method: "POST",
      body: JSON.stringify({ briefing_id: briefingId, question, language }),
    });
  },

  share(briefingId: string) {
    return j<{ share_token: string; url: string }>("/api/share", {
      method: "POST",
      body: JSON.stringify({ briefing_id: briefingId }),
    });
  },

  getShare(token: string) {
    return j<{
      caregiver_summary: string;
      priorities: string[];
      warnings: string[];
      language?: string;
    }>(`/api/share/${token}`);
  },

  samples() {
    return j<SampleDoc[]>("/api/samples");
  },

  history() {
    return j<HistoryItem[]>("/api/history");
  },
};
