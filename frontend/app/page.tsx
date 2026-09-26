"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, type Facets, type Filters, type Project, type Report } from "@/lib/api";
import { ReportView } from "./report-view";

type Mode = "ollama" | "claude" | "compare";

const MODES: [Mode, string][] = [["ollama", "Local model"], ["claude", "Claude"], ["compare", "Compare both"]];

export default function Home() {
  const [topic, setTopic] = useState("");
  const [filters, setFilters] = useState<Filters>({});
  const [mode, setMode] = useState<Mode>("ollama");
  const [facets, setFacets] = useState<Facets | null>(null);
  const [busy, setBusy] = useState(false);
  const [elapsed, setElapsed] = useState(0);
  const [error, setError] = useState("");
  const [sources, setSources] = useState<Project[] | null>(null);
  const [reports, setReports] = useState<[string, Report][] | null>(null);

  useEffect(() => {
    api<Facets>("/api/facets").then(setFacets).catch((e) => setError(`Backend not reachable: ${e.message}`));
  }, []);

  useEffect(() => {
    if (!busy) return;
    const start = Date.now();
    const t = setInterval(() => setElapsed(Math.round((Date.now() - start) / 1000)), 1000);
    return () => clearInterval(t);
  }, [busy]);

  // Claude and Compare only appear when the backend has an Anthropic key.
  const modes = MODES.filter(([m]) => m === "ollama" || facets?.models.includes("claude"));

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setElapsed(0);
    setError("");
    setSources(null);
    setReports(null);
    const body = { topic, filters, model: mode === "compare" ? "ollama" : mode };
    // Retrieval takes about a second; show the related projects while the model writes the report.
    const qs = new URLSearchParams({ q: topic });
    Object.entries(filters).forEach(([k, v]) => v !== undefined && qs.set(k, String(v)));
    api<Project[]>(`/api/search?${qs}`).then((s) => setSources((cur) => cur ?? s)).catch(() => {});
    try {
      if (mode === "compare") {
        const r = await api<{ claude: Report; ollama: Report; sources: Project[] }>("/api/compare", body);
        setReports([["Local model", r.ollama], ["Claude", r.claude]]);
        setSources(r.sources);
      } else {
        const r = await api<Report & { sources: Project[] }>("/api/analyze", body);
        setReports([["", r]]);
        setSources(r.sources);
      }
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  }

  const years = facets ? Array.from({ length: facets.years[1] - facets.years[0] + 1 }, (_, i) => facets.years[0] + i) : [];
  const set = (k: keyof Filters, v: string) =>
    setFilters((f) => ({ ...f, [k]: v === "" ? undefined : k.startsWith("year") ? Number(v) : v }));
  const field = "rounded border border-zinc-300 bg-white px-2 py-1.5 text-sm dark:border-zinc-700 dark:bg-zinc-900";

  return (
    <main className="mx-auto w-full max-w-6xl px-4 py-8">
      <h1 className="text-2xl font-semibold">Prior-work finder</h1>
      <p className="mt-1 text-sm text-zinc-600 dark:text-zinc-400">
        Describe your proposed project. The system finds related past DWIT projects in the ProjectHub archive and writes
        a report grounded in them.
      </p>

      <form onSubmit={submit} className="mt-6 space-y-4">
        <label className="block">
          <span className="text-sm font-medium">Proposed project</span>
          <textarea
            required
            minLength={10}
            maxLength={4000}
            rows={5}
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="The problem, who it is for, and how you plan to build it"
            className={`${field} mt-1 w-full`}
          />
        </label>

        <div className="flex flex-wrap items-end gap-3">
          <label className="flex flex-col text-sm">
            From year
            <select className={field} value={filters.year_from ?? ""} onChange={(e) => set("year_from", e.target.value)}>
              <option value="">Any</option>
              {years.map((y) => <option key={y}>{y}</option>)}
            </select>
          </label>
          <label className="flex flex-col text-sm">
            To year
            <select className={field} value={filters.year_to ?? ""} onChange={(e) => set("year_to", e.target.value)}>
              <option value="">Any</option>
              {years.map((y) => <option key={y}>{y}</option>)}
            </select>
          </label>
          <label className="flex flex-col text-sm">
            Project type
            <select className={field} value={filters.type ?? ""} onChange={(e) => set("type", e.target.value)}>
              <option value="">Any</option>
              {facets?.types.map((t) => <option key={t}>{t}</option>)}
            </select>
          </label>
          <label className="flex flex-col text-sm">
            Stream
            <select className={field} value={filters.stream ?? ""} onChange={(e) => set("stream", e.target.value)}>
              <option value="">Any</option>
              {facets?.streams.map((s) => <option key={s}>{s}</option>)}
            </select>
          </label>

          {modes.length > 1 && (
            <fieldset className="flex gap-3 text-sm">
              <legend className="sr-only">Model</legend>
              {modes.map(([m, label]) => (
                <label key={m} className="flex items-center gap-1">
                  <input type="radio" name="mode" checked={mode === m} onChange={() => setMode(m)} />
                  {label}
                </label>
              ))}
            </fieldset>
          )}

          <button
            disabled={busy}
            className="ml-auto rounded bg-zinc-900 px-4 py-2 text-sm font-medium text-white disabled:opacity-50 dark:bg-zinc-100 dark:text-zinc-900"
          >
            {busy ? `Writing report… ${Math.floor(elapsed / 60)}:${String(elapsed % 60).padStart(2, "0")}` : "Find prior work"}
          </button>
        </div>
        {busy && mode !== "claude" && (
          <p role="status" className="text-sm text-zinc-500">
            The local model runs on this computer&apos;s CPU and usually needs several minutes. The related projects are
            shown below as soon as they are found.
          </p>
        )}
      </form>

      {error && (
        <p role="alert" className="mt-6 rounded border border-red-300 bg-red-50 p-3 text-sm text-red-800 dark:border-red-800 dark:bg-red-950 dark:text-red-200">
          {error}
        </p>
      )}

      {sources && (
        <div className="mt-8 grid gap-8 lg:grid-cols-[1fr_16rem]">
          <div className="flex min-w-0 flex-col gap-8 xl:flex-row">
            {reports ? (
              reports.map(([title, r]) => <ReportView key={title} title={title} report={r} />)
            ) : (
              <p className="text-sm text-zinc-500">{busy ? "The report is being written…" : ""}</p>
            )}
          </div>
          <aside>
            <h2 className="text-sm font-semibold uppercase tracking-wide text-zinc-500">Retrieved projects</h2>
            <p className="mt-1 text-xs text-zinc-500">In retrieval order. Relevance is judged in the report, not here.</p>
            <ol className="mt-2 space-y-2 text-sm">
              {sources.map((p) => (
                <li key={p.id}>
                  <Link href={`/projects/${p.id}`} className="underline underline-offset-2">
                    #{p.id} {p.title}
                  </Link>
                  <span className="block text-xs text-zinc-500">{p.year} · {p.type} · {p.stream}</span>
                </li>
              ))}
            </ol>
          </aside>
        </div>
      )}
    </main>
  );
}
