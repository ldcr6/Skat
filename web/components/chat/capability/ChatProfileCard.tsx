"use client";

import Link from "next/link";
import {
  DEFAULT_PROFILE_CONFIG,
  formToRadarValues,
  parseProfileFromMarkdown,
  RADAR_LABELS,
  type ProfileFormConfig,
} from "@/components/profile/ProfileConfigPanel";

function profileDictToForm(
  profile: Record<string, unknown>,
): Partial<ProfileFormConfig> {
  const bg = (profile.background ?? {}) as Record<string, unknown>;
  const acad = (profile.academic_status ?? {}) as Record<string, unknown>;
  const style = (profile.learning_style ?? {}) as Record<string, unknown>;
  const career = (profile.career_goal ?? {}) as Record<string, unknown>;
  const skills = (profile.skills ?? {}) as Record<string, unknown>;
  const weak = (profile.weak_points ?? {}) as Record<string, unknown>;

  const languages = Array.isArray(skills.programming_languages)
    ? (skills.programming_languages as string[])
    : [];
  const mastered = Array.isArray(skills.mastered_topics)
    ? (skills.mastered_topics as string[])
    : [];
  const weakSubjects = Array.isArray(weak.subjects)
    ? (weak.subjects as string[])
    : [];

  return {
    grade: String(bg.grade ?? ""),
    major: String(bg.major ?? ""),
    goal: String(career.direction ?? ""),
    target_school: String(career.target_school ?? ""),
    target_job: String(career.target_role ?? ""),
    rank: String(acad.gpa_rank ?? ""),
    learning_style: String(style.primary ?? ""),
    focus_duration: String(style.focus_duration ?? ""),
    languages,
    mastered_subjects: mastered,
    weak_subjects: weakSubjects,
  };
}

function MiniRadar({ values }: { values: number[] }) {
  const size = 120;
  const center = size / 2;
  const radius = 44;
  const n = values.length;
  const points = values
    .map((v, i) => {
      const angle = (Math.PI * 2 * i) / n - Math.PI / 2;
      const r = (Math.max(0, Math.min(100, v)) / 100) * radius;
      return `${center + r * Math.cos(angle)},${center + r * Math.sin(angle)}`;
    })
    .join(" ");

  return (
    <svg width={size} height={size} className="mx-auto">
      {[0.25, 0.5, 0.75, 1].map((scale) => (
        <polygon
          key={scale}
          points={Array.from({ length: n }, (_, i) => {
            const angle = (Math.PI * 2 * i) / n - Math.PI / 2;
            const r = radius * scale;
            return `${center + r * Math.cos(angle)},${center + r * Math.sin(angle)}`;
          }).join(" ")}
          fill="none"
          stroke="var(--border)"
          strokeWidth="0.5"
        />
      ))}
      <polygon
        points={points}
        fill="var(--primary)"
        fillOpacity="0.2"
        stroke="var(--primary)"
        strokeWidth="1.5"
      />
    </svg>
  );
}

export default function ChatProfileCard({
  profileMarkdown,
  profileDict,
}: {
  profileMarkdown?: string;
  profileDict?: Record<string, unknown> | null;
}) {
  const parsedFromMd = profileMarkdown
    ? parseProfileFromMarkdown(profileMarkdown)
    : null;
  const formPartial = profileDict
    ? profileDictToForm(profileDict)
    : parsedFromMd ?? {};
  const radarValues = formToRadarValues({
    ...DEFAULT_PROFILE_CONFIG,
    ...formPartial,
  });

  const fields: Array<{ label: string; value: string }> = [];
  if (formPartial.grade) fields.push({ label: "年级", value: formPartial.grade });
  if (formPartial.major) fields.push({ label: "专业", value: formPartial.major });
  if (formPartial.goal) fields.push({ label: "目标", value: formPartial.goal });
  if (formPartial.rank) fields.push({ label: "成绩排名", value: formPartial.rank });
  if (formPartial.learning_style)
    fields.push({ label: "学习风格", value: formPartial.learning_style });
  if (formPartial.languages?.length)
    fields.push({ label: "编程语言", value: formPartial.languages.join("、") });
  if (formPartial.weak_subjects?.length)
    fields.push({
      label: "薄弱科目",
      value: formPartial.weak_subjects.join("、"),
    });

  if (fields.length === 0 && !profileMarkdown) return null;

  return (
    <div className="mt-3 rounded-xl border border-[var(--border)] bg-[var(--card)] p-4">
      <div className="mb-3 flex items-center justify-between gap-2">
        <p className="text-sm font-medium">👤 学生画像摘要</p>
        <Link
          href="/profile/dashboard"
          className="text-xs text-[var(--primary)] hover:underline"
        >
          查看完整画像
        </Link>
      </div>
      <div className="grid gap-4 sm:grid-cols-[140px_1fr]">
        <div>
          <MiniRadar values={radarValues} />
          <div className="mt-1 grid grid-cols-2 gap-x-1 gap-y-0.5 text-[9px] text-[var(--muted-foreground)]">
            {RADAR_LABELS.map((label) => (
              <span key={label} className="truncate">
                {label}
              </span>
            ))}
          </div>
        </div>
        {fields.length > 0 ? (
          <dl className="grid gap-2 sm:grid-cols-2">
            {fields.map((f) => (
              <div key={f.label} className="min-w-0">
                <dt className="text-[11px] text-[var(--muted-foreground)]">
                  {f.label}
                </dt>
                <dd className="text-[13px] font-medium break-words">{f.value}</dd>
              </div>
            ))}
          </dl>
        ) : null}
      </div>
    </div>
  );
}
