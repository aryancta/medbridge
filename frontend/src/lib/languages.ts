export type Language = {
  code: string;
  name: string;
  native: string;
  flag: string;
  rtl?: boolean;
};

export const LANGUAGES: Language[] = [
  { code: "en", name: "English", native: "English", flag: "🇺🇸" },
  { code: "es", name: "Spanish", native: "Español", flag: "🇪🇸" },
  { code: "zh", name: "Mandarin", native: "中文", flag: "🇨🇳" },
  { code: "hi", name: "Hindi", native: "हिन्दी", flag: "🇮🇳" },
  { code: "ar", name: "Arabic", native: "العربية", flag: "🇸🇦", rtl: true },
  { code: "fr", name: "French", native: "Français", flag: "🇫🇷" },
  { code: "tl", name: "Tagalog", native: "Tagalog", flag: "🇵🇭" },
  { code: "vi", name: "Vietnamese", native: "Tiếng Việt", flag: "🇻🇳" },
];

export function findLanguage(code: string): Language {
  return LANGUAGES.find((l) => l.code === code) || LANGUAGES[0];
}

export const BROWSER_SPEECH_LOCALE: Record<string, string> = {
  en: "en-US",
  es: "es-ES",
  zh: "zh-CN",
  hi: "hi-IN",
  ar: "ar-SA",
  fr: "fr-FR",
  tl: "fil-PH",
  vi: "vi-VN",
};
