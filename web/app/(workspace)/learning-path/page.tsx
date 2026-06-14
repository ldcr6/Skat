"use client";

import { useCallback, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useTranslation } from "react-i18next";
import PathRoadmap, {
  pathOutline,
} from "@/components/learning-path/PathRoadmap";
import {
  getActivePath,
  listPaths,
  type LearningPath,
} from "@/lib/path-api";
import {
  FileText,
  Loader2,
  Map,
  Network,
} from "lucide-react";

/** Hand off a capability + prompt to the Chat page. */
function handoffToChat(
  capability: string,
  message: string,
  autoSend = false,
) {
  try {
    window.sessionStorage.setItem(
      "skat:chat-handoff",
      JSON.stringify({ capability, message, autoSend }),
    );
  } catch {
    /* ignore storage failures */
  }
}

export default function LearningPathPage() {
  const { t } = useTranslation();
  const router = useRouter();
  const [paths, setPaths] = useState<LearningPath[]>([]);
  const [activePath, setActivePath] = useState<LearningPath | null>(null);
  const [loading, setLoading] = useState(true);

  const loadPaths = useCallback(async () => {
    try {
      const [active, all] = await Promise.all([
        getActivePath(),
        listPaths(),
      ]);
      setActivePath(active);
      setPaths(all);
    } catch (err) {
      console.error("Failed to load paths", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadPaths();
  }, [loadPaths]);

  const sendToAgent = useCallback(
    (capability: string, message: string, autoSend = true) => {
      handoffToChat(capability, message, autoSend);
      router.push("/chat");
    },
    [router],
  );

  const planByProfile = useCallback(() => {
    sendToAgent(
      "learning_path",
      "请依据我的学生画像，为我规划一条个性化的学习路径。",
      true,
    );
  }, [sendToAgent]);

  if (loading) {
    return (
      <div className="flex h-full min-h-0 items-center justify-center overflow-y-auto">
        <Loader2 className="h-6 w-6 animate-spin text-[var(--muted-foreground)]" />
      </div>
    );
  }

  return (
    <div className="h-full min-h-0 overflow-x-hidden overflow-y-auto [scrollbar-gutter:stable]">
      <div className="mx-auto min-w-0 max-w-4xl space-y-6 p-6 pb-10">
      <div className="flex flex-wrap items-center gap-3">
        <Map className="h-6 w-6 shrink-0 text-[var(--primary)]" />
        <h1 className="text-2xl font-bold">学习路径</h1>
        <button
          onClick={planByProfile}
          className="ml-auto flex shrink-0 items-center gap-1.5 rounded-md bg-[var(--primary)] px-3 py-1.5 text-sm font-medium text-[var(--primary-foreground)] hover:opacity-90"
        >
          <Network className="h-4 w-4" />
          {activePath ? "重新按画像规划" : "按画像规划路径"}
        </button>
      </div>

      {activePath ? (
        <>
          <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
            <h2 className="mb-1 break-words text-lg font-semibold">
              {activePath.title}
            </h2>
            <p className="mb-4 break-words text-sm text-[var(--muted-foreground)]">
              目标：{activePath.goal}
            </p>
            <div className="flex flex-wrap gap-2">
              <button
                onClick={() =>
                  sendToAgent(
                    "visualize",
                    `请用思维导图（Mermaid mindmap）梳理这条学习路径的知识结构。所有节点标签与说明请使用简体中文：\n\n${pathOutline(activePath)}`,
                  )
                }
                className="flex items-center gap-1.5 rounded-md border border-[var(--border)] px-3 py-1.5 text-sm hover:bg-[var(--accent)]"
              >
                <Network className="h-4 w-4" />
                生成思维导图
              </button>
              <button
                onClick={() =>
                  sendToAgent(
                    "deep_research",
                    `请围绕以下学习路径生成一份系统的学习文档（含每个阶段的要点、推荐资源与练习建议）。全文请使用简体中文：\n\n${pathOutline(activePath)}`,
                  )
                }
                className="flex items-center gap-1.5 rounded-md border border-[var(--border)] px-3 py-1.5 text-sm hover:bg-[var(--accent)]"
              >
                <FileText className="h-4 w-4" />
                生成学习文档
              </button>
            </div>
          </div>
          <PathRoadmap path={activePath} onAgentAction={sendToAgent} />
        </>
      ) : (
        <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-8 text-center">
          <p className="text-[var(--muted-foreground)]">
            尚无学习路径。点击下方按钮，Skat 会依据你的学生画像直接为你规划。
          </p>
          <button
            onClick={planByProfile}
            className="mt-4 inline-flex items-center gap-1.5 rounded-md bg-[var(--primary)] px-4 py-2 text-sm font-medium text-[var(--primary-foreground)] hover:opacity-90"
          >
            <Network className="h-4 w-4" />
            按画像规划路径
          </button>
        </div>
      )}

      {paths.length > 1 && (
        <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
          <h2 className="mb-4 text-lg font-semibold">历史路径</h2>
          <div className="space-y-2">
            {paths
              .filter((p) => p.id !== activePath?.id)
              .map((p) => (
                <div
                  key={p.id}
                  className="flex min-w-0 items-center justify-between gap-3 rounded-lg border border-[var(--border)] p-3"
                >
                  <div className="min-w-0">
                    <p className="truncate font-medium">{p.title}</p>
                    <p className="text-xs text-[var(--muted-foreground)]">
                      {new Date(p.created_at * 1000).toLocaleDateString()}
                    </p>
                  </div>
                  <span
                    className={`rounded-full px-2 py-0.5 text-xs ${
                      p.status === "active"
                        ? "bg-green-500/10 text-green-500"
                        : "bg-[var(--muted)] text-[var(--muted-foreground)]"
                    }`}
                  >
                    {p.status}
                  </span>
                </div>
              ))}
          </div>
        </div>
      )}
      </div>
    </div>
  );
}
