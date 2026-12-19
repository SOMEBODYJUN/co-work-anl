// Session timestamps come from both browser ISO strings and the CLI registry's
// Unix seconds. Keep every desktop view on one interpretation.
export function timestampMillis(value) {
  if (value instanceof Date) return value.valueOf();
  if (typeof value === "number" || (typeof value === "string" && /^[-+]?\d+(?:\.\d+)?$/.test(value.trim()))) {
    const numeric = Number(value);
    if (!Number.isFinite(numeric)) return NaN;
    return Math.abs(numeric) < 1e11 ? numeric * 1000 : numeric;
  }
  if (typeof value !== "string" || !value.trim()) return NaN;
  const parsed = Date.parse(value);
  return Number.isFinite(parsed) ? parsed : NaN;
}

export function timestampDate(value) {
  const millis = timestampMillis(value);
  return Number.isFinite(millis) ? new Date(millis) : null;
}

export function formatDateTime(value, timeZone, locale = "zh-CN") {
  const date = timestampDate(value);
  if (!date) return "未知时间";
  const options = {
    year: "numeric",
    month: "numeric",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hour12: false,
  };
  if (timeZone) options.timeZone = timeZone;
  try {
    return new Intl.DateTimeFormat(locale, options).format(date);
  } catch {
    delete options.timeZone;
    return new Intl.DateTimeFormat(locale, options).format(date);
  }
}
