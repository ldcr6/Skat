/** Extractors + suggested prompts for profile / assessment / learning_path in chat. */

import type { LearningPath } from "@/lib/path-api";

export interface SuggestedPrompt {
  label: string;
  message: string;
  /** Fire immediately on click (like Learning Path page handoff). */
  autoSend?: boolean;
}

export interface AssessmentQuestion {
  type: string;
  question: string;
  options?: string[];
  answer?: string;
  explanation?: string;
  topic?: string;
  difficulty?: string;
}

export const CAPABILITY_SUGGESTED_PROMPTS: Record<string, SuggestedPrompt[]> = {
  profile: [
    { label: "构建我的学习画像", message: "帮我通过对话构建学习画像", autoSend: true },
    { label: "查看当前画像", message: "请总结并展示我当前的学生画像", autoSend: true },
    { label: "更新薄弱科目", message: "我想更新画像里的薄弱科目，请先问我需要补充什么", autoSend: true },
  ],
  assessment: [
    { label: "开始综合测评", message: "请依据我的学生画像，对我进行综合测评并出题", autoSend: true },
    { label: "Python 测评", message: "请针对 Python 编程能力对我进行测评", autoSend: true },
    { label: "数据结构与算法", message: "请针对数据结构与算法对我进行测评", autoSend: true },
  ],
  learning_path: [
    {
      label: "生成我的学习路径规划",
      message: "请依据我的学生画像，为我规划一条个性化的学习路径。",
      autoSend: true,
    },
    {
      label: "按目标重新规划",
      message: "请根据我的画像，为我重新规划学习路径，并说明各阶段重点。",
      autoSend: true,
    },
    {
      label: "补充学习资源",
      message: "请为我的当前学习路径各节点补充 GitHub 项目与视频资源。",
      autoSend: true,
    },
  ],
};

export function getSuggestedPrompts(capability: string | null): SuggestedPrompt[] {
  if (!capability) return [];
  return CAPABILITY_SUGGESTED_PROMPTS[capability] ?? [];
}

export function extractLearningPath(
  metadata: Record<string, unknown> | undefined,
): LearningPath | null {
  if (!metadata?.path || typeof metadata.path !== "object") return null;
  const path = metadata.path as LearningPath;
  if (!path.id || !Array.isArray(path.nodes)) return null;
  return path;
}

export function extractAssessmentQuestions(
  metadata: Record<string, unknown> | undefined,
): AssessmentQuestion[] | null {
  const raw = metadata?.questions;
  if (!Array.isArray(raw) || raw.length === 0) return null;
  const parsed: AssessmentQuestion[] = [];
  for (const item of raw) {
    if (!item || typeof item !== "object") continue;
    const q = item as Record<string, unknown>;
    const question = String(q.question ?? "").trim();
    if (!question) continue;
    parsed.push({
      type: String(q.type ?? "题目"),
      question,
      options: Array.isArray(q.options)
        ? q.options.map((o) => String(o))
        : undefined,
      answer: q.answer != null ? String(q.answer) : undefined,
      explanation:
        q.explanation != null ? String(q.explanation) : undefined,
      topic: q.topic != null ? String(q.topic) : undefined,
      difficulty: q.difficulty != null ? String(q.difficulty) : undefined,
    });
  }
  return parsed.length ? parsed : null;
}

export function hasAssessmentEvaluation(
  metadata: Record<string, unknown> | undefined,
): boolean {
  return Boolean(metadata?.evaluation && typeof metadata.evaluation === "object");
}

export function extractProfilePayload(
  metadata: Record<string, unknown> | undefined,
): Record<string, unknown> | null {
  const profile = metadata?.profile;
  if (!profile || typeof profile !== "object") return null;
  return profile as Record<string, unknown>;
}
