const KEY = "medbridge.session";

export function getSessionId(): string {
  if (typeof window === "undefined") return "server";
  let sid = window.localStorage.getItem(KEY);
  if (!sid) {
    sid = "sess_" + Math.random().toString(36).slice(2) + Date.now().toString(36);
    window.localStorage.setItem(KEY, sid);
  }
  return sid;
}
