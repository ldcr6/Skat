"use client";

import Link from "next/link";
import PathRoadmap from "@/components/learning-path/PathRoadmap";
import type { LearningPath } from "@/lib/path-api";

export default function ChatPathViewer({ path }: { path: LearningPath }) {
  return (
    <div className="mt-3 min-w-0 rounded-xl border border-[var(--border)] bg-[var(--background)]/40 p-4">
      <div className="mb-3 flex flex-wrap items-start justify-between gap-2">
        <div className="min-w-0">
          <p className="text-sm font-medium break-words">{path.title}</p>
          {path.goal ? (
            <p className="mt-0.5 text-xs text-[var(--muted-foreground)] break-words">
              目标：{path.goal}
            </p>
          ) : null}
        </div>
        <Link
          href="/learning-path"
          className="shrink-0 text-xs text-[var(--primary)] hover:underline"
        >
          在学习路径页打开
        </Link>
      </div>
      <PathRoadmap path={path} showProgress compact interactive />
    </div>
  );
}
