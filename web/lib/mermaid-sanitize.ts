/** Post-process Mermaid source before render (mirrors skat/agents/visualize/utils.py). */

const MINDMAP_ROOT_RE = /^\s*root\s*\(\(/i;

function sanitizeMindmapLabel(label: string): string {
  let s = (label || "").trim();
  if (!s) return s;
  s = s.replace(/\[/g, "【").replace(/\]/g, "】");
  s = s.replace(/->/g, "→");
  s = s.replace(/'/g, "′");
  if (s.includes("(") || s.includes(")")) {
    s = s.replace(/\(/g, "（").replace(/\)/g, "）");
  }
  return s.replace(/\s+/g, " ").trim();
}

function sanitizeMindmapSource(code: string): string {
  return code
    .split("\n")
    .map((line) => {
      const stripped = line.replace(/^[\t ]+/, "");
      if (!stripped) return line;
      const lower = stripped.toLowerCase();
      if (lower.startsWith("mindmap") || stripped.startsWith("%%")) return line;
      if (MINDMAP_ROOT_RE.test(line)) return line;
      const indent = line.slice(0, line.length - stripped.length);
      return indent + sanitizeMindmapLabel(stripped);
    })
    .join("\n");
}

export function sanitizeMermaidCode(code: string): string {
  const text = (code || "").trim();
  if (!text) return text;
  const head = text.split("\n")[0]?.trim().toLowerCase() ?? "";
  if (head === "mindmap" || head.startsWith("mindmap ")) {
    return sanitizeMindmapSource(text);
  }
  return text;
}
