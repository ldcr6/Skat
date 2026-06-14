"use client";

import { useCallback, useEffect, useState } from "react";
import {
  updateNodeStatus,
  type LearningPath,
  type PathNode,
} from "@/lib/path-api";
import {
  CheckCircle2,
  Circle,
  Clock,
  FileText,
  Github,
  Network,
  PlayCircle,
  Star,
  Video,
} from "lucide-react";

const STATUS_ICONS: Record<string, typeof Circle> = {
  pending: Circle,
  in_progress: PlayCircle,
  completed: CheckCircle2,
};

const STATUS_COLORS: Record<string, string> = {
  pending: "text-[var(--muted-foreground)]",
  in_progress: "text-blue-500",
  completed: "text-green-500",
};

function NodeResourcesView({
  resources,
  title,
  onAgentAction,
  compact,
}: {
  resources?: PathNode["resources"];
  title: string;
  onAgentAction?: (capability: string, message: string) => void;
  compact?: boolean;
}) {
  const repos = resources?.repos ?? [];
  const videos = resources?.videos ?? [];
  const docs = resources?.docs ?? [];
  const mindmaps = resources?.mindmaps ?? [];

  const hasResources =
    repos.length + videos.length + docs.length + mindmaps.length > 0;
  const hasActions = Boolean(onAgentAction);

  if (!hasResources && !hasActions) return null;

  return (
    <div className="mt-3 min-w-0 space-y-3 border-t border-[var(--border)] pt-3">
      {hasActions ? (
        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() =>
              onAgentAction!(
                "visualize",
                `请用思维导图（Mermaid mindmap）梳理「${title}」的知识结构与学习要点。所有节点标签与说明请使用简体中文。`,
              )
            }
            className="flex items-center gap-1 rounded-md border border-[var(--border)] px-2 py-1 text-xs hover:bg-[var(--accent)]"
          >
            <Network className="h-3 w-3" /> 思维导图
          </button>
          <button
            type="button"
            onClick={() =>
              onAgentAction!(
                "deep_research",
                `请围绕「${title}」生成一份系统的学习文档，包含核心概念、要点、推荐资源与练习建议。全文请使用简体中文。`,
              )
            }
            className="flex items-center gap-1 rounded-md border border-[var(--border)] px-2 py-1 text-xs hover:bg-[var(--accent)]"
          >
            <FileText className="h-3 w-3" /> 学习文档
          </button>
        </div>
      ) : null}
      {repos.length > 0 && (
        <div>
          <p className="mb-1 flex items-center gap-1 text-xs font-medium text-[var(--muted-foreground)]">
            <Github className="h-3 w-3" /> 代码 / GitHub 项目
          </p>
          <div className="space-y-2">
            {repos.slice(0, compact ? 2 : repos.length).map((r) => (
              <a
                key={r.url}
                href={r.url}
                target="_blank"
                rel="noreferrer"
                className="block rounded-md border border-[var(--border)]/60 px-3 py-2 text-xs transition-colors hover:bg-[var(--accent)]"
              >
                <div className="flex flex-wrap items-center gap-x-2 gap-y-0.5">
                  <span className="font-medium text-[var(--primary)] break-all">
                    {r.name}
                  </span>
                  {r.stars > 0 && (
                    <span className="flex shrink-0 items-center gap-0.5 text-[var(--muted-foreground)]">
                      <Star className="h-3 w-3" />
                      {r.stars}
                    </span>
                  )}
                </div>
                {!compact && r.description ? (
                  <p className="mt-1 line-clamp-2 break-words text-[var(--muted-foreground)]">
                    {r.description}
                  </p>
                ) : null}
              </a>
            ))}
          </div>
        </div>
      )}
      {!compact && mindmaps.length > 0 && (
        <div>
          <p className="mb-1 flex items-center gap-1 text-xs font-medium text-[var(--muted-foreground)]">
            <Network className="h-3 w-3" /> 思维导图
          </p>
          <div className="flex flex-wrap gap-2">
            {mindmaps.map((m) => (
              <a
                key={m.url}
                href={m.url}
                target="_blank"
                rel="noreferrer"
                className="max-w-full truncate rounded-md border border-[var(--border)] px-2 py-1 text-xs hover:bg-[var(--accent)]"
              >
                {m.title}
              </a>
            ))}
          </div>
        </div>
      )}
      {!compact && docs.length > 0 && (
        <div>
          <p className="mb-1 flex items-center gap-1 text-xs font-medium text-[var(--muted-foreground)]">
            <FileText className="h-3 w-3" /> 文档资料
          </p>
          <div className="flex flex-wrap gap-2">
            {docs.map((d) => (
              <a
                key={d.url}
                href={d.url}
                target="_blank"
                rel="noreferrer"
                className="rounded-md border border-[var(--border)] px-2 py-1 text-xs hover:bg-[var(--accent)]"
              >
                {d.title}
              </a>
            ))}
          </div>
        </div>
      )}
      {videos.length > 0 && (
        <div>
          <p className="mb-1 flex items-center gap-1 text-xs font-medium text-[var(--muted-foreground)]">
            <Video className="h-3 w-3" /> 视频教程
          </p>
          <div className="flex flex-wrap gap-2">
            {videos.slice(0, compact ? 2 : videos.length).map((v) => (
              <a
                key={v.url}
                href={v.url}
                target="_blank"
                rel="noreferrer"
                className="rounded-md border border-[var(--border)] px-2 py-1 text-xs hover:bg-[var(--accent)]"
              >
                {v.title}
              </a>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

function NodeCard({
  node,
  index,
  isLast,
  onStatusChange,
  onAgentAction,
  compact,
}: {
  node: PathNode;
  index: number;
  isLast: boolean;
  onStatusChange?: (nodeId: string, status: string) => void;
  onAgentAction?: (capability: string, message: string) => void;
  compact?: boolean;
}) {
  const Icon = STATUS_ICONS[node.status] || Circle;
  const color = STATUS_COLORS[node.status] || "";
  const nextStatus =
    node.status === "pending"
      ? "in_progress"
      : node.status === "in_progress"
        ? "completed"
        : null;

  return (
    <div className="flex min-w-0 gap-4">
      <div className="flex shrink-0 flex-col items-center">
        <div
          className={`flex h-8 w-8 items-center justify-center rounded-full border-2 ${
            node.status === "completed"
              ? "border-green-500 bg-green-500/10"
              : node.status === "in_progress"
                ? "border-blue-500 bg-blue-500/10"
                : "border-[var(--border)] bg-[var(--card)]"
          }`}
        >
          <Icon className={`h-4 w-4 ${color}`} />
        </div>
        {!isLast && (
          <div className="mt-1 w-0.5 flex-1 min-h-4 bg-[var(--border)]" />
        )}
      </div>

      <div className="mb-4 min-w-0 flex-1 rounded-lg border border-[var(--border)] bg-[var(--card)] p-4">
        <div className="flex items-start justify-between gap-3">
          <div className="min-w-0 flex-1">
            <h3 className="font-semibold break-words">
              节点 {index + 1}：{node.title}
            </h3>
            <p className="mt-1 text-sm text-[var(--muted-foreground)] break-words">
              {node.description}
            </p>
          </div>
          {nextStatus && onStatusChange ? (
            <button
              type="button"
              onClick={() => onStatusChange(node.id, nextStatus)}
              className="shrink-0 rounded-md border border-[var(--border)] px-2 py-1 text-xs hover:bg-[var(--accent)]"
            >
              {nextStatus === "in_progress" ? "开始" : "完成"}
            </button>
          ) : null}
        </div>
        <div className="mt-2 flex gap-4 text-xs text-[var(--muted-foreground)]">
          <span className="flex items-center gap-1">
            <Clock className="h-3 w-3" />
            {node.estimated_days} 天
          </span>
          {node.knowledge_base ? <span>📚 {node.knowledge_base}</span> : null}
        </div>

        <NodeResourcesView
          resources={node.resources}
          title={node.title}
          onAgentAction={onAgentAction}
          compact={compact}
        />
      </div>
    </div>
  );
}

export default function PathRoadmap({
  path,
  onAgentAction,
  showProgress = true,
  compact = false,
  interactive = true,
}: {
  path: LearningPath;
  onAgentAction?: (capability: string, message: string) => void;
  showProgress?: boolean;
  /** Fewer resources per node (for in-chat embed). */
  compact?: boolean;
  /** When false, node status buttons are hidden (read-only embed). */
  interactive?: boolean;
}) {
  const [nodes, setNodes] = useState(path.nodes);

  useEffect(() => {
    setNodes(path.nodes);
  }, [path.id, path.nodes]);

  const handleStatusChange = useCallback(
    async (nodeId: string, status: string) => {
      await updateNodeStatus(nodeId, status);
      setNodes((prev) =>
        prev.map((n) => (n.id === nodeId ? { ...n, status } : n)),
      );
    },
    [],
  );

  const completed = nodes.filter((n) => n.status === "completed").length;
  const total = nodes.length;
  const progress = total > 0 ? Math.round((completed / total) * 100) : 0;

  return (
    <div className="min-w-0">
      {showProgress && (
        <div className="mb-4">
          <div className="flex items-center justify-between text-sm">
            <span className="text-[var(--muted-foreground)]">
              进度：{completed}/{total} 节点
            </span>
            <span className="font-medium">{progress}%</span>
          </div>
          <div className="mt-2 h-2 rounded-full bg-[var(--muted)]">
            <div
              className="h-full rounded-full bg-[var(--primary)] transition-all"
              style={{ width: `${progress}%` }}
            />
          </div>
        </div>
      )}

      <div className="min-w-0">
        {nodes.map((node, i) => (
          <NodeCard
            key={node.id}
            node={node}
            index={i}
            isLast={i === nodes.length - 1}
            onStatusChange={interactive ? handleStatusChange : undefined}
            onAgentAction={onAgentAction}
            compact={compact}
          />
        ))}
      </div>
    </div>
  );
}

/** Compact text outline for agent handoffs. */
export function pathOutline(path: LearningPath): string {
  const lines = path.nodes.map(
    (n, i) =>
      `${i + 1}. ${n.title}${n.description ? ` — ${n.description}` : ""}`,
  );
  return `学习目标：${path.goal}\n\n学习路径节点：\n${lines.join("\n")}`;
}
