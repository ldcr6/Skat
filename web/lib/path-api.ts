/** Learning Path API client. */

import { apiUrl } from "./api";

export interface RepoResource {
  name: string;
  url: string;
  description: string;
  stars: number;
  language: string;
}

export interface VideoResource {
  title: string;
  url: string;
  platform: string;
}

export interface DocResource {
  title: string;
  url: string;
  kind: string;
}

export interface MindmapResource {
  title: string;
  url: string;
  kind: string;
}

export interface NodeResources {
  repos?: RepoResource[];
  videos?: VideoResource[];
  docs?: DocResource[];
  mindmaps?: MindmapResource[];
}

export interface PathNode {
  id: string;
  path_id: string;
  title: string;
  description: string;
  seq_order: number;
  status: string;
  estimated_days: number;
  knowledge_base: string;
  resources?: NodeResources;
  created_at: number;
}

export interface LearningPath {
  id: string;
  title: string;
  goal: string;
  profile_snapshot: string;
  status: string;
  nodes: PathNode[];
  created_at: number;
  updated_at: number;
}

export async function getActivePath(): Promise<LearningPath | null> {
  const res = await fetch(apiUrl("/api/v1/learning-path/active"), {
    credentials: "include",
  });
  if (!res.ok) throw new Error("Failed to fetch active path");
  const data = await res.json();
  return data.path ?? null;
}

export async function getPath(pathId: string): Promise<LearningPath> {
  const res = await fetch(apiUrl(`/api/v1/learning-path/${pathId}`), {
    credentials: "include",
  });
  if (!res.ok) throw new Error("Failed to fetch path");
  const data = await res.json();
  return data.path;
}

export async function listPaths(): Promise<LearningPath[]> {
  const res = await fetch(apiUrl("/api/v1/learning-path/list"), {
    credentials: "include",
  });
  if (!res.ok) throw new Error("Failed to list paths");
  const data = await res.json();
  return data.paths ?? [];
}

export async function updateNodeStatus(
  nodeId: string,
  status: string,
): Promise<void> {
  const res = await fetch(
    apiUrl(`/api/v1/learning-path/node/${nodeId}/status`),
    {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      credentials: "include",
      body: JSON.stringify({ status }),
    },
  );
  if (!res.ok) throw new Error("Failed to update node status");
}
