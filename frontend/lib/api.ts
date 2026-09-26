export const API = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export type Project = {
  id: number;
  title: string;
  year: number;
  type: string;
  stream: string;
  semester: string;
  authors: string[];
  tags: string[];
  abstract: string;
  duplicates: number[];
  rank?: number;
};

export type Report = { report_md: string; check: string[] } | { error: string };

export type Filters = { year_from?: number; year_to?: number; type?: string; stream?: string };

export type Facets = { types: string[]; streams: string[]; years: [number, number]; models: string[] };

export async function api<T>(path: string, body?: unknown): Promise<T> {
  const res = await fetch(API + path, {
    method: body ? "POST" : "GET",
    headers: body ? { "content-type": "application/json" } : undefined,
    body: body ? JSON.stringify(body) : undefined,
    cache: "no-store",
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(typeof data.detail === "string" ? data.detail : `HTTP ${res.status}`);
  return data as T;
}
