"use client";

import type { AssessmentQuestion } from "@/lib/capability-chat-types";

export default function AssessmentQuestionsCard({
  questions,
}: {
  questions: AssessmentQuestion[];
}) {
  return (
    <div className="mt-3 space-y-3 rounded-xl border border-[var(--border)] bg-[var(--card)] p-4">
      <p className="text-sm font-medium text-[var(--foreground)]">
        📝 测评题目（共 {questions.length} 题）
      </p>
      <p className="text-xs text-[var(--muted-foreground)]">
        请在下方输入框按「1. 答案 2. 答案」编号作答，我会为你评分并更新画像。
      </p>
      <ol className="space-y-4">
        {questions.map((q, i) => (
          <li key={i} className="min-w-0">
            <div className="flex flex-wrap items-baseline gap-2">
              <span className="shrink-0 text-sm font-semibold text-[var(--primary)]">
                第 {i + 1} 题
              </span>
              <span className="rounded-full bg-[var(--muted)] px-2 py-0.5 text-[10px] text-[var(--muted-foreground)]">
                {q.type}
              </span>
              {q.difficulty ? (
                <span className="text-[10px] text-[var(--muted-foreground)]">
                  {q.difficulty}
                </span>
              ) : null}
            </div>
            <p className="mt-1.5 text-[13px] leading-relaxed break-words text-[var(--foreground)]">
              {q.question}
            </p>
            {q.options && q.options.length > 0 ? (
              <ul className="mt-2 space-y-1 pl-1">
                {q.options.map((opt, j) => (
                  <li
                    key={j}
                    className="text-[12px] text-[var(--muted-foreground)] break-words"
                  >
                    {opt}
                  </li>
                ))}
              </ul>
            ) : null}
          </li>
        ))}
      </ol>
    </div>
  );
}
