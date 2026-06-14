"use client";

/**
 * ProfileConfigPanel — multi-step form for building student profile.
 *
 * Renders in the right-side SessionActivityPanel (like QuizConfigPanel).
 * Three steps: Background → Ability & Style → Skills & Weaknesses.
 * Includes a mini radar chart preview that updates in real-time.
 */

import { memo, useCallback, useEffect, useMemo, useState } from "react";
import { ChevronLeft, ChevronRight, Check, UserCheck } from "lucide-react";
import { useTranslation } from "react-i18next";

/* ------------------------------------------------------------------ */
/*  Types                                                              */
/* ------------------------------------------------------------------ */

export interface ProfileFormConfig {
  step: number;
  // Step 1
  grade: string;
  major: string;
  goal: string;
  // Step 2
  target_school: string;
  target_job: string;
  rank: string;
  learning_style: string;
  focus_duration: string;
  // Step 3
  languages: string[];
  mastered_subjects: string[];
  weak_subjects: string[];
}

export const DEFAULT_PROFILE_CONFIG: ProfileFormConfig = {
  step: 1,
  grade: "",
  major: "",
  goal: "",
  target_school: "",
  target_job: "",
  rank: "",
  learning_style: "",
  focus_duration: "",
  languages: [],
  mastered_subjects: [],
  weak_subjects: [],
};

/**
 * Parse an L3 profile markdown document into form fields. Shared by the chat
 * config panel (pre-fill) and the profile dashboard (radar) so both views are
 * driven by the exact same parse of the exact same stored profile.
 */
export function parseProfileFromMarkdown(
  text: string,
): Partial<ProfileFormConfig> | null {
  if (!text?.trim()) return null;
  const result: Record<string, unknown> = {};
  const fieldMap: Record<string, string> = {
    年级: "grade",
    专业: "major",
    学习目标: "goal",
    成绩排名: "rank",
    学习风格: "learning_style",
    专注时长: "focus_duration",
    目标学校: "target_school",
    目标岗位: "target_job",
  };
  for (const line of text.split("\n")) {
    const m = line.match(/^- \*\*(.+?)\*\*:\s*(.+)$/);
    if (!m) continue;
    const key = m[1].trim();
    const val = m[2].trim();
    if (fieldMap[key]) {
      result[fieldMap[key]] = val;
    } else if (key === "编程语言") {
      result.languages = val.split(",").map((s) => s.trim()).filter(Boolean);
    } else if (key === "已掌握理论" || key === "已掌握科目") {
      result.mastered_subjects = val
        .split(",")
        .map((s) => s.trim())
        .filter(Boolean);
    } else if (key === "薄弱知识点") {
      result.weak_subjects = val.split(",").map((s) => s.trim()).filter(Boolean);
    }
  }
  return Object.keys(result).length > 0
    ? (result as Partial<ProfileFormConfig>)
    : null;
}

/* ------------------------------------------------------------------ */
/*  Chip selector                                                      */
/* ------------------------------------------------------------------ */

function ChipGroup({
  options,
  value,
  onChange,
}: {
  options: string[];
  value: string;
  onChange: (v: string) => void;
}) {
  return (
    <div className="flex flex-wrap gap-1.5">
      {options.map((opt) => (
        <button
          key={opt}
          type="button"
          onClick={() => onChange(opt)}
          className={`rounded-full border px-2.5 py-1 text-[11px] font-medium transition-all ${
            value === opt
              ? "border-[var(--primary)]/50 bg-[var(--primary)]/10 text-[var(--primary)]"
              : "border-[var(--border)]/40 text-[var(--muted-foreground)] hover:border-[var(--primary)]/30 hover:text-[var(--foreground)]"
          }`}
        >
          {opt}
        </button>
      ))}
    </div>
  );
}

function TagGroup({
  options,
  values,
  onChange,
}: {
  options: string[];
  values: string[];
  onChange: (v: string[]) => void;
}) {
  const toggle = (tag: string) => {
    onChange(
      values.includes(tag)
        ? values.filter((v) => v !== tag)
        : [...values, tag],
    );
  };
  return (
    <div className="flex flex-wrap gap-1.5">
      {options.map((opt) => (
        <button
          key={opt}
          type="button"
          onClick={() => toggle(opt)}
          className={`rounded-full border px-2.5 py-1 text-[11px] font-medium transition-all ${
            values.includes(opt)
              ? "border-[var(--primary)]/50 bg-[var(--primary)]/10 text-[var(--primary)]"
              : "border-[var(--border)]/40 text-[var(--muted-foreground)] hover:border-[var(--primary)]/30 hover:text-[var(--foreground)]"
          }`}
        >
          {values.includes(opt) && <Check className="mr-0.5 inline h-3 w-3" />}
          {opt}
        </button>
      ))}
    </div>
  );
}

/* ------------------------------------------------------------------ */
/*  Mini radar chart (SVG)                                             */
/* ------------------------------------------------------------------ */

export const RADAR_LABELS = ["背景", "学业", "风格", "目标", "技能", "薄弱"];

function MiniRadarChart({ values }: { values: number[] }) {
  const size = 160;
  const center = size / 2;
  const radius = 60;
  const n = 6;
  const angleStep = (2 * Math.PI) / n;

  const getPoint = (index: number, value: number) => {
    const angle = angleStep * index - Math.PI / 2;
    const r = (value / 100) * radius;
    return {
      x: center + r * Math.cos(angle),
      y: center + r * Math.sin(angle),
    };
  };

  const gridLevels = [25, 50, 75, 100];
  const grid = gridLevels.map((level) => {
    const pts = Array.from({ length: n }, (_, i) => getPoint(i, level))
      .map((p) => `${p.x},${p.y}`)
      .join(" ");
    return (
      <polygon
        key={level}
        points={pts}
        fill="none"
        stroke="var(--border)"
        strokeWidth={0.5}
        opacity={0.4}
      />
    );
  });

  const axes = Array.from({ length: n }, (_, i) => {
    const p = getPoint(i, 100);
    const lp = getPoint(i, 115);
    return (
      <g key={i}>
        <line
          x1={center}
          y1={center}
          x2={p.x}
          y2={p.y}
          stroke="var(--border)"
          strokeWidth={0.5}
          opacity={0.3}
        />
        <text
          x={lp.x}
          y={lp.y}
          textAnchor="middle"
          dominantBaseline="middle"
          fontSize={9}
          fill="var(--muted-foreground)"
        >
          {RADAR_LABELS[i]}
        </text>
      </g>
    );
  });

  const dataPoints = values
    .map((v, i) => getPoint(i, v))
    .map((p) => `${p.x},${p.y}`)
    .join(" ");

  return (
    <svg
      width={size}
      height={size}
      viewBox={`0 0 ${size} ${size}`}
      className="mx-auto"
    >
      {grid}
      {axes}
      <polygon
        points={dataPoints}
        fill="var(--primary)"
        fillOpacity={0.12}
        stroke="var(--primary)"
        strokeWidth={1.5}
      />
      {values.map((v, i) => {
        const p = getPoint(i, v);
        return <circle key={i} cx={p.x} cy={p.y} r={3} fill="var(--primary)" />;
      })}
    </svg>
  );
}

/* ------------------------------------------------------------------ */
/*  Form → Radar values mapping                                        */
/* ------------------------------------------------------------------ */

export function formToRadarValues(config: ProfileFormConfig): number[] {
  const gradeMap: Record<string, number> = {
    大一: 25,
    大二: 40,
    大三: 60,
    大四: 75,
    研究生: 90,
  };
  const rankMap: Record<string, number> = {
    "前10%": 90,
    "前30%": 70,
    中等: 50,
    逆袭中: 30,
  };
  const styleMap: Record<string, number> = {
    看视频: 60,
    读文档: 70,
    写代码: 80,
    混合: 75,
  };
  const goalMap: Record<string, number> = {
    考研: 80,
    就业: 70,
    出国: 75,
    还不确定: 40,
  };

  return [
    gradeMap[config.grade] ?? 50,
    rankMap[config.rank] ?? 50,
    styleMap[config.learning_style] ?? 50,
    goalMap[config.goal] ?? 50,
    Math.min(config.languages.length * 20, 90),
    Math.max(100 - config.weak_subjects.length * 15, 20),
  ];
}

/* ------------------------------------------------------------------ */
/*  Main component                                                     */
/* ------------------------------------------------------------------ */

interface ProfileConfigPanelProps {
  value: ProfileFormConfig;
  onChange: (next: ProfileFormConfig) => void;
  onStepChange?: (step: number) => void;
  /**
   * Reports whether the panel is in a confirmable state, which gates the
   * Confirm button in the parent CapabilityConfigCard. True when an existing
   * profile is shown as-is (Mode B "looks fine"), or when the cold-start form
   * has reached step 3 with the required step 1/2 fields filled.
   */
  onReadyChange?: (ready: boolean) => void;
  /**
   * Submit the profile directly (form mode). Fires the chat turn with the
   * current form config so the backend takes the fast form-based path and
   * finishes immediately — no need to also press the composer send button.
   */
  onSubmit?: () => void;
  hasExistingProfile?: boolean;
  existingProfileText?: string;
}

const GRADES = ["大一", "大二", "大三", "大四", "研究生"];
const MAJORS = [
  "计算机科学",
  "软件工程",
  "人工智能",
  "电子信息",
  "数学",
  "其他",
];
const GOALS = ["考研", "就业", "出国", "还不确定"];
const RANKS = ["前10%", "前30%", "中等", "逆袭中"];
const STYLES = ["看视频", "读文档", "写代码", "混合"];
const DURATIONS = ["30分钟内", "30-60分钟", "1-2小时", "2小时+"];
const LANGUAGES = ["Python", "C/C++", "Java", "JavaScript", "Go", "Rust"];
const SUBJECTS = [
  "高等数学",
  "概率论",
  "线性代数",
  "数据结构",
  "算法设计",
  "操作系统",
  "计算机网络",
  "计算机组成",
  "数据库",
  "编译原理",
];

export default memo(function ProfileConfigPanel({
  value,
  onChange,
  onStepChange,
  onReadyChange,
  onSubmit,
  hasExistingProfile = false,
  existingProfileText = "",
}: ProfileConfigPanelProps) {
  const { t } = useTranslation();
  const [step, setStep] = useState(1);
  // `hasExistingProfile` arrives asynchronously (parent fetches the profile
  // after mount), so `showForm` cannot be derived once from the initial prop.
  // Mirror the prop into state, but stop mirroring after the user explicitly
  // chooses to edit / rebuild so we don't yank them back to the preview.
  const [showForm, setShowForm] = useState(!hasExistingProfile);
  const [userToggledForm, setUserToggledForm] = useState(false);

  useEffect(() => {
    if (!userToggledForm) setShowForm(!hasExistingProfile);
  }, [hasExistingProfile, userToggledForm]);

  // Notify parent of step changes
  useEffect(() => {
    onStepChange?.(step);
  }, [step, onStepChange]);

  // Mode B (existing profile shown as-is) is immediately confirmable;
  // the cold-start form is confirmable only at step 3 with prerequisites met.
  const ready = useMemo(() => {
    if (!showForm && hasExistingProfile) return true;
    if (!showForm) return false;
    const prereqs = Boolean(
      value.grade &&
        value.major &&
        value.goal &&
        value.rank &&
        value.learning_style &&
        value.focus_duration,
    );
    return prereqs && step === 3;
  }, [showForm, hasExistingProfile, value, step]);

  useEffect(() => {
    onReadyChange?.(ready);
  }, [ready, onReadyChange]);

  const update = useCallback(
    <K extends keyof ProfileFormConfig>(key: K, val: ProfileFormConfig[K]) => {
      onChange({ ...value, [key]: val });
    },
    [value, onChange],
  );

  const radarValues = useMemo(() => formToRadarValues(value), [value]);

  const canNext = useMemo(() => {
    if (step === 1) return Boolean(value.grade && value.major && value.goal);
    if (step === 2)
      return Boolean(value.rank && value.learning_style && value.focus_duration);
    return true;
  }, [step, value]);

  const handleNext = useCallback(() => {
    if (step < 3) setStep(step + 1);
  }, [step]);

  const handlePrev = useCallback(() => {
    if (step > 1) setStep(step - 1);
  }, [step]);

  return (
    <div
      className="space-y-3"
      onKeyDown={(e) => {
        if (e.key === "Enter") {
          e.preventDefault();
          e.stopPropagation();
        }
      }}
    >
      {/* Header */}
      <div className="flex items-center gap-2 px-1">
        <UserCheck
          size={13}
          strokeWidth={1.8}
          className="shrink-0 text-[var(--muted-foreground)]"
        />
        <span className="text-[12px] font-semibold tracking-[0.005em] text-[var(--foreground)]">
          学习画像
        </span>
        {!showForm && (
          <span className="ml-auto text-[10px] text-[var(--primary)]">
            已有画像
          </span>
        )}
        {showForm && (
          <span className="ml-auto text-[10px] text-[var(--muted-foreground)]/60">
            步骤 {step}/3
          </span>
        )}
      </div>

      {/* Existing profile preview */}
      {!showForm && hasExistingProfile && (
        <div className="space-y-3 px-1">
          <div className="rounded-lg border border-[var(--border)]/30 bg-[var(--background)]/30 p-3">
            <pre className="whitespace-pre-wrap text-[11px] leading-relaxed text-[var(--muted-foreground)]">
              {existingProfileText}
            </pre>
          </div>
          <p className="px-0.5 text-[10.5px] leading-relaxed text-[var(--muted-foreground)]/70">
            看起来没问题？点击下方「确认」即可直接发送；或选择修改 / 重新构建。
          </p>
          <div className="flex gap-2">
            <button
              type="button"
              onClick={() => {
                setUserToggledForm(true);
                setShowForm(true);
              }}
              className="flex h-[30px] flex-1 items-center justify-center rounded-lg border border-[var(--border)]/40 text-[11px] font-medium text-[var(--muted-foreground)] transition-colors hover:bg-[var(--muted)]/40 hover:text-[var(--foreground)]"
            >
              修改画像
            </button>
            <button
              type="button"
              onClick={() => {
                onChange({ ...DEFAULT_PROFILE_CONFIG });
                setUserToggledForm(true);
                setShowForm(true);
                setStep(1);
              }}
              className="flex h-[30px] flex-1 items-center justify-center rounded-lg bg-[var(--primary)]/10 text-[11px] font-medium text-[var(--primary)] transition-opacity hover:opacity-80"
            >
              重新构建
            </button>
          </div>
          {/* Radar preview */}
          <div className="rounded-lg border border-[var(--border)]/25 bg-[var(--background)]/30 p-2">
            <MiniRadarChart values={radarValues} />
          </div>
        </div>
      )}

      {/* Form content (hidden when showing existing profile preview) */}
      {showForm && (
        <>
          {/* Step indicator dots */}
          <div className="flex items-center justify-center gap-1.5">
            {[1, 2, 3].map((s) => (
              <div
                key={s}
                className={`h-1.5 rounded-full transition-all ${
                  s === step
                    ? "w-5 bg-[var(--primary)]"
                    : s < step
                      ? "w-1.5 bg-[var(--primary)]/50"
                      : "w-1.5 bg-[var(--muted)]"
                }`}
              />
            ))}
          </div>

          {/* Step content */}
          <div className="min-h-[200px] space-y-3 px-1">
            {step === 1 && (
              <>
                <SectionLabel>年级</SectionLabel>
                <ChipGroup
                  options={GRADES}
                  value={value.grade}
                  onChange={(v) => update("grade", v)}
                />
                <SectionLabel>专业</SectionLabel>
                <select
                  value={value.major}
                  onChange={(e) => update("major", e.target.value)}
                  className="h-[30px] w-full rounded-lg border border-[var(--border)]/30 bg-[var(--background)]/50 px-2.5 text-[12px] text-[var(--foreground)] outline-none transition-colors hover:border-[var(--border)]/50 focus:border-[var(--primary)]/35"
                >
                  <option value="">选择专业</option>
                  {MAJORS.map((m) => (
                    <option key={m} value={m}>
                      {m}
                    </option>
                  ))}
                </select>
                <SectionLabel>未来规划</SectionLabel>
                <ChipGroup
                  options={GOALS}
                  value={value.goal}
                  onChange={(v) => update("goal", v)}
                />
                {value.goal === "考研" && (
                  <>
                    <SectionLabel>目标院校</SectionLabel>
                    <input
                      value={value.target_school}
                      onChange={(e) => update("target_school", e.target.value)}
                      placeholder="如：浙江大学"
                      className="h-[30px] w-full rounded-lg border border-[var(--border)]/30 bg-[var(--background)]/50 px-2.5 text-[12px] text-[var(--foreground)] outline-none placeholder:text-[var(--muted-foreground)]/40 focus:border-[var(--primary)]/35"
                    />
                  </>
                )}
                {value.goal === "就业" && (
                  <>
                    <SectionLabel>目标岗位</SectionLabel>
                    <input
                      value={value.target_job}
                      onChange={(e) => update("target_job", e.target.value)}
                      placeholder="如：后端开发"
                      className="h-[30px] w-full rounded-lg border border-[var(--border)]/30 bg-[var(--background)]/50 px-2.5 text-[12px] text-[var(--foreground)] outline-none placeholder:text-[var(--muted-foreground)]/40 focus:border-[var(--primary)]/35"
                    />
                  </>
                )}
              </>
            )}

            {step === 2 && (
              <>
                <SectionLabel>成绩排名</SectionLabel>
                <ChipGroup
                  options={RANKS}
                  value={value.rank}
                  onChange={(v) => update("rank", v)}
                />
                <SectionLabel>学习风格</SectionLabel>
                <ChipGroup
                  options={STYLES}
                  value={value.learning_style}
                  onChange={(v) => update("learning_style", v)}
                />
                <SectionLabel>单次专注时长</SectionLabel>
                <ChipGroup
                  options={DURATIONS}
                  value={value.focus_duration}
                  onChange={(v) => update("focus_duration", v)}
                />
              </>
            )}

            {step === 3 && (
              <>
                <SectionLabel>编程语言（多选）</SectionLabel>
                <TagGroup
                  options={LANGUAGES}
                  values={value.languages}
                  onChange={(v) => update("languages", v)}
                />
                <SectionLabel>已掌握科目（多选）</SectionLabel>
                <TagGroup
                  options={SUBJECTS}
                  values={value.mastered_subjects}
                  onChange={(v) => update("mastered_subjects", v)}
                />
                <SectionLabel>薄弱科目（多选）</SectionLabel>
                <TagGroup
                  options={SUBJECTS}
                  values={value.weak_subjects}
                  onChange={(v) => update("weak_subjects", v)}
                />
              </>
            )}
          </div>

          {/* Radar preview */}
          <div className="rounded-lg border border-[var(--border)]/25 bg-[var(--background)]/30 p-2">
            <MiniRadarChart values={radarValues} />
          </div>

          {/* Navigation buttons */}
          <div className="flex items-center gap-2 px-1">
            {step > 1 ? (
              <button
                type="button"
                onClick={handlePrev}
                className="flex h-[30px] flex-1 items-center justify-center gap-1 rounded-lg border border-[var(--border)]/40 text-[11px] font-medium text-[var(--muted-foreground)] transition-colors hover:bg-[var(--muted)]/40 hover:text-[var(--foreground)]"
              >
                <ChevronLeft size={12} />
                上一步
              </button>
            ) : (
              <div className="flex-1" />
            )}
            {step < 3 ? (
              <button
                type="button"
                onClick={handleNext}
                disabled={!canNext}
                className="flex h-[30px] flex-1 items-center justify-center gap-1 rounded-lg bg-[var(--primary)] text-[11px] font-medium text-[var(--primary-foreground)] transition-opacity hover:opacity-90 disabled:opacity-40 disabled:cursor-not-allowed"
              >
                下一步
                <ChevronRight size={12} />
              </button>
            ) : (
              <button
                type="button"
                onClick={() => onSubmit?.()}
                disabled={!ready || !onSubmit}
                className="flex h-[30px] flex-1 items-center justify-center gap-1 rounded-lg bg-[var(--primary)] text-[11px] font-medium text-[var(--primary-foreground)] transition-opacity hover:opacity-90 disabled:opacity-40 disabled:cursor-not-allowed"
              >
                <Check size={12} />
                生成画像
              </button>
            )}
          </div>
        </>
      )}
    </div>
  );
});

/* ------------------------------------------------------------------ */
/*  Helpers                                                            */
/* ------------------------------------------------------------------ */

function SectionLabel({ children }: { children: React.ReactNode }) {
  return (
    <span className="block text-[10px] font-medium text-[var(--muted-foreground)]/60 mt-1">
      {children}
    </span>
  );
}
