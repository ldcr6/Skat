"use client";

import type { SuggestedPrompt } from "@/lib/capability-chat-types";

export default function SuggestedPrompts({
  prompts,
  disabled,
  onSelect,
}: {
  prompts: SuggestedPrompt[];
  disabled?: boolean;
  onSelect: (prompt: SuggestedPrompt) => void;
}) {
  if (!prompts.length) return null;

  return (
    <div className="mb-3 flex flex-wrap justify-center gap-2 px-1">
      {prompts.map((prompt) => (
        <button
          key={prompt.label}
          type="button"
          disabled={disabled}
          onClick={() => onSelect(prompt)}
          className="rounded-full border border-[var(--border)]/70 bg-[var(--card)] px-3.5 py-1.5 text-[13px] text-[var(--foreground)] transition-colors hover:border-[var(--primary)]/40 hover:bg-[var(--primary)]/[0.06] disabled:cursor-not-allowed disabled:opacity-50"
        >
          {prompt.label}
        </button>
      ))}
    </div>
  );
}
