"use client";

import { useCallback, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useTranslation } from "react-i18next";
import {
  listAssessments,
  getAssessment,
  type Assessment,
} from "@/lib/assessment-api";
import {
  CheckCircle2,
  ClipboardCheck,
  Clock,
  Loader2,
  Sparkles,
  XCircle,
} from "lucide-react";

/** Common subjects to ask before generating a profile-based assessment. */
const SUBJECTS = [
  "数学",
  "编程 / 算法",
  "英语",
  "物理",
  "化学",
  "数据结构",
  "机器学习",
];

/** Hand off the assessment capability to Chat and auto-send the turn. */
function startAssessment(router: ReturnType<typeof useRouter>, subject: string) {
  const topic = subject.trim() || "综合";
  try {
    window.sessionStorage.setItem(
      "skat:chat-handoff",
      JSON.stringify({
        capability: "assessment",
        message: `请就《${topic}》对我进行综合测评，依据我的学生画像出题。`,
        autoSend: true,
      }),
    );
  } catch {
    /* ignore storage failures */
  }
  router.push("/chat");
}

function StartAssessmentCard() {
  const router = useRouter();
  const [custom, setCustom] = useState("");

  return (
    <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
      <div className="mb-3 flex items-center gap-2">
        <Sparkles className="h-5 w-5 text-[var(--primary)]" />
        <h2 className="font-semibold">开始新测评</h2>
      </div>
      <p className="mb-4 text-sm text-[var(--muted-foreground)]">
        先选择要测评的大致学科，Skat 会依据你的学生画像智能出题。
      </p>
      <div className="mb-4 flex flex-wrap gap-2">
        {SUBJECTS.map((s) => (
          <button
            key={s}
            onClick={() => startAssessment(router, s)}
            className="rounded-full border border-[var(--border)] px-3 py-1.5 text-sm hover:bg-[var(--accent)]"
          >
            {s}
          </button>
        ))}
      </div>
      <div className="flex gap-2">
        <input
          value={custom}
          onChange={(e) => setCustom(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && custom.trim()) startAssessment(router, custom);
          }}
          placeholder="自定义学科 / 主题…"
          className="flex-1 rounded-md border border-[var(--border)] bg-[var(--background)] px-3 py-2 text-sm outline-none focus:border-[var(--primary)]"
        />
        <button
          onClick={() => startAssessment(router, custom)}
          disabled={!custom.trim()}
          className="rounded-md bg-[var(--primary)] px-4 py-2 text-sm font-medium text-[var(--primary-foreground)] hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-50"
        >
          开始测评
        </button>
      </div>
    </div>
  );
}

function AbilityChart({ ability }: { ability: Record<string, number> }) {
  const entries = Object.entries(ability);
  if (entries.length === 0) return null;

  return (
    <div className="space-y-2">
      {entries.map(([topic, score]) => (
        <div key={topic}>
          <div className="flex items-center justify-between text-sm">
            <span>{topic}</span>
            <span className="font-medium">{score}</span>
          </div>
          <div className="mt-1 h-2 rounded-full bg-[var(--muted)]">
            <div
              className="h-full rounded-full bg-[var(--primary)] transition-all"
              style={{ width: `${Math.min(score, 100)}%` }}
            />
          </div>
        </div>
      ))}
    </div>
  );
}

function AssessmentReport({ assessment }: { assessment: Assessment }) {
  return (
    <div className="space-y-6">
      {/* Score */}
      <div className="text-center">
        <div className="inline-flex h-24 w-24 items-center justify-center rounded-full border-4 border-[var(--primary)]">
          <span className="text-3xl font-bold text-[var(--primary)]">
            {assessment.total_score}
          </span>
        </div>
        <p className="mt-2 text-sm text-[var(--muted-foreground)]">总分</p>
      </div>

      {/* Ability */}
      {Object.keys(assessment.ability_json).length > 0 && (
        <div>
          <h3 className="mb-3 font-semibold">各维度能力</h3>
          <AbilityChart ability={assessment.ability_json} />
        </div>
      )}

      {/* Weak Points */}
      {assessment.weak_points.length > 0 && (
        <div>
          <h3 className="mb-3 font-semibold">⚠️ 薄弱知识点</h3>
          <div className="flex flex-wrap gap-2">
            {assessment.weak_points.map((wp) => (
              <span
                key={wp}
                className="rounded-full bg-red-500/10 px-3 py-1 text-sm text-red-500"
              >
                {wp}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Analysis */}
      {assessment.ai_analysis && (
        <div>
          <h3 className="mb-3 font-semibold">💡 综合分析</h3>
          <p className="text-sm text-[var(--muted-foreground)]">
            {assessment.ai_analysis}
          </p>
        </div>
      )}

      {/* Questions */}
      {assessment.questions.length > 0 && (
        <div>
          <h3 className="mb-3 font-semibold">逐题反馈</h3>
          <div className="space-y-3">
            {assessment.questions.map((q, i) => {
              const quiz = parseQuizContent(q.quiz_content);
              return (
                <div
                  key={q.id}
                  className="rounded-lg border border-[var(--border)] p-4"
                >
                  <div className="flex items-start gap-2">
                    {q.is_correct ? (
                      <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-green-500" />
                    ) : (
                      <XCircle className="mt-0.5 h-4 w-4 shrink-0 text-red-500" />
                    )}
                    <div className="flex-1">
                      <p className="text-sm font-medium">
                        第{i + 1}题（{quiz.type}）
                      </p>
                      <p className="mt-1 text-sm">{quiz.question}</p>
                      {q.user_answer && (
                        <p className="mt-1 text-sm text-[var(--muted-foreground)]">
                          你的答案：{q.user_answer}
                        </p>
                      )}
                      {q.ai_feedback && (
                        <p className="mt-1 text-sm text-blue-500">
                          {q.ai_feedback}
                        </p>
                      )}
                    </div>
                    <span className="shrink-0 text-sm font-medium">
                      {q.score}分
                    </span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}

function parseQuizContent(content: string): {
  type: string;
  question: string;
  options?: string[];
  answer?: string;
} {
  try {
    return JSON.parse(content);
  } catch {
    return { type: "未知", question: content };
  }
}

export default function AssessmentPage() {
  const { t } = useTranslation();
  const [assessments, setAssessments] = useState<Assessment[]>([]);
  const [selected, setSelected] = useState<Assessment | null>(null);
  const [loading, setLoading] = useState(true);

  const loadAssessments = useCallback(async () => {
    try {
      const data = await listAssessments();
      setAssessments(data);
      if (data.length > 0 && data[0].status === "completed") {
        const detail = await getAssessment(data[0].id);
        setSelected(detail);
      }
    } catch (err) {
      console.error("Failed to load assessments", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadAssessments();
  }, [loadAssessments]);

  const handleSelectAssessment = useCallback(async (id: string) => {
    try {
      const detail = await getAssessment(id);
      setSelected(detail);
    } catch (err) {
      console.error("Failed to load assessment detail", err);
    }
  }, []);

  if (loading) {
    return (
      <div className="flex h-full items-center justify-center">
        <Loader2 className="h-6 w-6 animate-spin text-[var(--muted-foreground)]" />
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-4xl space-y-6 p-6">
      <div className="flex items-center gap-3">
        <ClipboardCheck className="h-6 w-6 text-[var(--primary)]" />
        <h1 className="text-2xl font-bold">学习测评</h1>
      </div>

      <StartAssessmentCard />

      {assessments.length === 0 ? (
        <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-8 text-center">
          <p className="text-[var(--muted-foreground)]">
            尚无测评记录。在上方选择学科即可开始你的第一次测评。
          </p>
        </div>
      ) : (
        <div className="grid gap-6 md:grid-cols-3">
          {/* Assessment list */}
          <div className="space-y-2">
            <h2 className="mb-2 font-semibold">测评记录</h2>
            {assessments.map((a) => (
              <button
                key={a.id}
                onClick={() => void handleSelectAssessment(a.id)}
                className={`w-full rounded-lg border p-3 text-left transition-colors ${
                  selected?.id === a.id
                    ? "border-[var(--primary)] bg-[var(--primary)]/5"
                    : "border-[var(--border)] hover:bg-[var(--accent)]"
                }`}
              >
                <div className="flex items-center justify-between">
                  <span className="text-sm font-medium">
                    {a.assessment_type === "diagnostic"
                      ? "诊断测评"
                      : a.assessment_type === "summative"
                        ? "总结测评"
                        : "形成性测评"}
                  </span>
                  <span
                    className={`rounded-full px-2 py-0.5 text-xs ${
                      a.status === "completed"
                        ? "bg-green-500/10 text-green-500"
                        : "bg-blue-500/10 text-blue-500"
                    }`}
                  >
                    {a.status === "completed" ? "已完成" : "进行中"}
                  </span>
                </div>
                <div className="mt-1 flex items-center gap-2 text-xs text-[var(--muted-foreground)]">
                  <Clock className="h-3 w-3" />
                  {new Date(a.started_at * 1000).toLocaleDateString()}
                  {a.status === "completed" && (
                    <span className="ml-auto font-medium">
                      {a.total_score}分
                    </span>
                  )}
                </div>
              </button>
            ))}
          </div>

          {/* Assessment detail */}
          <div className="md:col-span-2">
            {selected ? (
              <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
                <AssessmentReport assessment={selected} />
              </div>
            ) : (
              <div className="flex h-40 items-center justify-center rounded-xl border border-[var(--border)] bg-[var(--card)]">
                <p className="text-[var(--muted-foreground)]">
                  选择一条测评记录查看详情
                </p>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
