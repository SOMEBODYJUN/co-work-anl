// Modified for the Windows workstation edition. See NOTICE.md.
import labels from "./labels.json";
import type { GroupedExtension } from "./types";
export function methodLabel(item: { name: string }): string[] {
  return Object.hasOwnProperty.call(labels, item.name)
    ? (labels as Record<string, string[]>)[item.name]
    : [];
}
export function purposes(item: GroupedExtension) {
  return [...new Set([...item.tags, methodLabel(item)[1]].filter(Boolean))];
}
export function findTerms(
  query: string,
  fields: (string | null | undefined)[],
) {
  const combined = fields.filter(Boolean).join(" ").toLowerCase();
  return query
    .trim()
    .toLowerCase()
    .split(/\s+/u)
    .every((word) => combined.includes(word));
}
