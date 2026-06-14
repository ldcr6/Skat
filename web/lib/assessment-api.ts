/** Assessment API client. */

import { apiUrl } from "./api";

export interface AssessmentQuestion {
  id: string;
  assessment_id: string;
  quiz_content: string;
  seq_order: number;
  user_answer: string;
  is_correct: number;
  score: number;
  ai_feedback: string;
}

export interface Assessment {
  id: string;
  assessment_type: string;
  status: string;
  total_score: number;
  ability_json: Record<string, number>;
  weak_points: string[];
  ai_analysis: string;
  questions: AssessmentQuestion[];
  started_at: number;
  completed_at: number | null;
}

export async function listAssessments(): Promise<Assessment[]> {
  const res = await fetch(apiUrl("/api/v1/assessment/list"), {
    credentials: "include",
  });
  if (!res.ok) throw new Error("Failed to list assessments");
  const data = await res.json();
  return data.assessments ?? [];
}

export async function getAssessment(
  assessmentId: string,
): Promise<Assessment> {
  const res = await fetch(apiUrl(`/api/v1/assessment/${assessmentId}`), {
    credentials: "include",
  });
  if (!res.ok) throw new Error("Failed to fetch assessment");
  const data = await res.json();
  return data.assessment;
}

export async function submitAnswer(
  assessmentId: string,
  questionId: string,
  userAnswer: string,
  isCorrect: boolean,
  score: number,
  aiFeedback: string,
): Promise<void> {
  const res = await fetch(
    apiUrl(`/api/v1/assessment/${assessmentId}/submit`),
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      credentials: "include",
      body: JSON.stringify({
        question_id: questionId,
        user_answer: userAnswer,
        is_correct: isCorrect,
        score,
        ai_feedback: aiFeedback,
      }),
    },
  );
  if (!res.ok) throw new Error("Failed to submit answer");
}
