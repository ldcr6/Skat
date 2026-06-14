/** Profile API client. */

import { apiUrl } from "./api";

export interface ProfileData {
  profile_text: string;
  exists: boolean;
}

export interface ProfileUpdate {
  major?: string;
  grade?: string;
  knowledge_level?: string;
  learning_style?: string;
  goal?: string;
  weak_points?: string[];
  interests?: string[];
  cognitive_style?: string;
}

export async function getProfile(): Promise<ProfileData> {
  const res = await fetch(apiUrl("/api/v1/profile"), {
    credentials: "include",
  });
  if (!res.ok) throw new Error("Failed to fetch profile");
  return res.json();
}

export async function updateProfile(
  update: ProfileUpdate,
): Promise<{ profile_text: string }> {
  const res = await fetch(apiUrl("/api/v1/profile/update"), {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    credentials: "include",
    body: JSON.stringify(update),
  });
  if (!res.ok) throw new Error("Failed to update profile");
  return res.json();
}
