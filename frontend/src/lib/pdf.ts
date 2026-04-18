export function downloadQuestionsAsHtml(title: string, questions: string[]) {
  const html = `<!doctype html>
<html><head><meta charset="utf-8"><title>${escapeHtml(title)}</title>
<style>
  body { font-family: -apple-system, Segoe UI, sans-serif; max-width: 720px; margin: 48px auto; padding: 0 24px; color: #1a2233; }
  h1 { font-family: Georgia, serif; font-size: 26px; margin-bottom: 8px; }
  .lead { color: #5a6675; margin-bottom: 28px; }
  ol { padding-left: 22px; }
  li { margin-bottom: 14px; font-size: 15px; line-height: 1.6; }
  @media print { body { margin: 24px; } }
</style></head>
<body>
  <h1>Questions to Ask Your Doctor</h1>
  <div class="lead">From your ${escapeHtml(title)} via MedBridge.</div>
  <ol>${questions.map((q) => `<li>${escapeHtml(q)}</li>`).join("")}</ol>
  <script>window.print && setTimeout(() => window.print(), 400);</script>
</body></html>`;
  const blob = new Blob([html], { type: "text/html" });
  const url = URL.createObjectURL(blob);
  const w = window.open(url, "_blank");
  if (!w) {
    const a = document.createElement("a");
    a.href = url;
    a.download = "questions.html";
    a.click();
  }
}

function escapeHtml(s: string) {
  return s.replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c] as string)
  );
}
