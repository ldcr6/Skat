"use client";

import { useCallback, useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { getProfile, type ProfileData } from "@/lib/profile-api";
import {
  DEFAULT_PROFILE_CONFIG,
  formToRadarValues,
  parseProfileFromMarkdown,
  RADAR_LABELS,
} from "@/components/profile/ProfileConfigPanel";
import { Loader2, UserCheck } from "lucide-react";

interface ProfileField {
  label: string;
  icon: string;
  value: string;
}

interface ParsedProfile {
  fields: ProfileField[];
  weakPoints: string[];
  interests: string[];
}

function parseProfileMarkdown(text: string): ParsedProfile {
  const fields: ProfileField[] = [];
  const weakPoints: string[] = [];
  const interests: string[] = [];

  const fieldIcons: Record<string, string> = {
    专业: "🎓",
    年级: "📚",
    学校层级: "🏫",
    成绩排名: "📈",
    学习风格: "🧠",
    学习目标: "🎯",
    目标学校: "🎯",
    目标岗位: "💼",
    专注时长: "⏱️",
    编程语言: "💻",
    已掌握理论: "📖",
    四六级: "📝",
    认知风格: "🔍",
    知识水平: "📈",
    兴趣偏好: "💡",
  };

  for (const line of text.split("\n")) {
    const match = line.match(/^- \*\*(.+?)\*\*:\s*(.+)$/);
    if (match) {
      const key = match[1].trim();
      const val = match[2].trim();

      if (key === "薄弱知识点") {
        weakPoints.push(...val.split(",").map((s) => s.trim()).filter(Boolean));
      } else if (key === "最近掌握") {
        // Show mastered items as positive tags, not weak points
        interests.push(...val.split(",").map((s) => `✅ ${s.trim()}`).filter(Boolean));
      } else if (key === "兴趣偏好") {
        interests.push(...val.split(",").map((s) => s.trim()).filter(Boolean));
      } else {
        fields.push({
          label: key,
          icon: fieldIcons[key] || "📋",
          value: val,
        });
      }
    }
  }

  return { fields, weakPoints, interests };
}

// Simple radar chart using SVG
function RadarChart({
  dimensions,
}: {
  dimensions: { label: string; value: number }[];
}) {
  const size = 280;
  const center = size / 2;
  const radius = 100;
  const n = dimensions.length;

  if (n < 3) return null;

  const angleStep = (2 * Math.PI) / n;

  const getPoint = (index: number, value: number) => {
    const angle = angleStep * index - Math.PI / 2;
    const r = (value / 100) * radius;
    return {
      x: center + r * Math.cos(angle),
      y: center + r * Math.sin(angle),
    };
  };

  // Grid circles
  const circles = [20, 40, 60, 80, 100].map((level) => {
    const points = Array.from({ length: n }, (_, i) =>
      getPoint(i, level),
    )
      .map((p) => `${p.x},${p.y}`)
      .join(" ");
    return (
      <polygon
        key={level}
        points={points}
        fill="none"
        stroke="var(--border)"
        strokeWidth={0.5}
        opacity={0.5}
      />
    );
  });

  // Data polygon
  const dataPoints = dimensions
    .map((d, i) => getPoint(i, d.value))
    .map((p) => `${p.x},${p.y}`)
    .join(" ");

  // Axis lines + labels
  const axes = dimensions.map((d, i) => {
    const p = getPoint(i, 100);
    const labelP = getPoint(i, 115);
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
          x={labelP.x}
          y={labelP.y}
          textAnchor="middle"
          dominantBaseline="middle"
          fontSize={11}
          fill="var(--muted-foreground)"
        >
          {d.label}
        </text>
      </g>
    );
  });

  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
      {circles}
      {axes}
      <polygon
        points={dataPoints}
        fill="var(--primary)"
        fillOpacity={0.15}
        stroke="var(--primary)"
        strokeWidth={2}
      />
      {dimensions.map((d, i) => {
        const p = getPoint(i, d.value);
        return (
          <circle
            key={i}
            cx={p.x}
            cy={p.y}
            r={4}
            fill="var(--primary)"
          />
        );
      })}
    </svg>
  );
}

export default function ProfileDashboardPage() {
  const { t } = useTranslation();
  const [profile, setProfile] = useState<ProfileData | null>(null);
  const [loading, setLoading] = useState(true);

  const loadProfile = useCallback(async () => {
    try {
      const data = await getProfile();
      setProfile(data);
    } catch (err) {
      console.error("Failed to load profile", err);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadProfile();
  }, [loadProfile]);

  if (loading) {
    return (
      <div className="flex h-full items-center justify-center">
        <Loader2 className="h-6 w-6 animate-spin text-[var(--muted-foreground)]" />
      </div>
    );
  }

  const parsed = profile?.profile_text
    ? parseProfileMarkdown(profile.profile_text)
    : null;

  // Radar uses the SAME 6-dimension model as the chat ProfileConfigPanel,
  // driven by the same parse of the same L3 profile — so both views stay in
  // sync for any given profile.
  const radarFormConfig = {
    ...DEFAULT_PROFILE_CONFIG,
    ...(profile?.profile_text
      ? (parseProfileFromMarkdown(profile.profile_text) ?? {})
      : {}),
  };
  const radarValues = formToRadarValues(radarFormConfig);
  const radarDimensions = RADAR_LABELS.map((label, i) => ({
    label,
    value: radarValues[i],
  }));

  return (
    <div className="mx-auto max-w-4xl space-y-6 p-6">
      <div className="flex items-center gap-3">
        <UserCheck className="h-6 w-6 text-[var(--primary)]" />
        <h1 className="text-2xl font-bold">学生画像</h1>
      </div>

      {!profile?.exists ? (
        <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-8 text-center">
          <p className="text-[var(--muted-foreground)]">
            尚未构建画像。请在 Chat 中选择{" "}
            <strong>Profile</strong> capability 开始对话构建。
          </p>
        </div>
      ) : (
        <div className="grid gap-6 md:grid-cols-2">
          {/* Radar Chart */}
          <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
            <h2 className="mb-4 text-lg font-semibold">能力概览</h2>
            <div className="flex justify-center">
              <RadarChart dimensions={radarDimensions} />
            </div>
          </div>

          {/* Profile Fields */}
          <div className="space-y-3">
            {parsed?.fields.map((field) => (
              <div
                key={field.label}
                className="rounded-lg border border-[var(--border)] bg-[var(--card)] p-4"
              >
                <div className="flex items-center gap-2">
                  <span className="text-lg">{field.icon}</span>
                  <span className="text-sm text-[var(--muted-foreground)]">
                    {field.label}
                  </span>
                </div>
                <p className="mt-1 font-medium">{field.value}</p>
              </div>
            ))}
          </div>

          {/* Weak Points */}
          {parsed?.weakPoints && parsed.weakPoints.length > 0 && (
            <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
              <h2 className="mb-3 text-lg font-semibold">
                ⚠️ 薄弱知识点
              </h2>
              <div className="flex flex-wrap gap-2">
                {parsed.weakPoints.map((wp) => (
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

          {/* Interests */}
          {parsed?.interests && parsed.interests.length > 0 && (
            <div className="rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
              <h2 className="mb-3 text-lg font-semibold">💡 兴趣偏好</h2>
              <div className="flex flex-wrap gap-2">
                {parsed.interests.map((interest) => (
                  <span
                    key={interest}
                    className="rounded-full bg-blue-500/10 px-3 py-1 text-sm text-blue-500"
                  >
                    {interest}
                  </span>
                ))}
              </div>
            </div>
          )}

          {/* Raw Profile Text */}
          <div className="md:col-span-2 rounded-xl border border-[var(--border)] bg-[var(--card)] p-6">
            <h2 className="mb-3 text-lg font-semibold">原始画像数据</h2>
            <pre className="whitespace-pre-wrap text-sm text-[var(--muted-foreground)]">
              {profile?.profile_text}
            </pre>
          </div>
        </div>
      )}
    </div>
  );
}
