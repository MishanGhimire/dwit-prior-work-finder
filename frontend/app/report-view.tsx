import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import type { Report } from "@/lib/api";

export function ReportView({ title, report }: { title?: string; report: Report }) {
  return (
    <section className="min-w-0 flex-1">
      {title && <h2 className="mb-2 text-sm font-semibold uppercase tracking-wide text-zinc-500">{title}</h2>}
      {"error" in report ? (
        <p role="alert" className="rounded border border-red-300 bg-red-50 p-3 text-sm text-red-800 dark:border-red-800 dark:bg-red-950 dark:text-red-200">
          {report.error}
        </p>
      ) : (
        <>
          {report.check.length > 0 && (
            <div role="status" className="mb-4 rounded border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900 dark:border-amber-700 dark:bg-amber-950 dark:text-amber-100">
              <p className="font-medium">The grounding checker still flags this report. Verify these points against the sources:</p>
              <ul className="mt-1 list-disc pl-5">
                {report.check.map((c) => <li key={c}>{c}</li>)}
              </ul>
            </div>
          )}
          <article className="prose prose-zinc max-w-none dark:prose-invert prose-table:text-sm">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>{report.report_md}</ReactMarkdown>
          </article>
        </>
      )}
    </section>
  );
}
