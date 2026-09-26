import Link from "next/link";
import { notFound } from "next/navigation";
import { API, type Project } from "@/lib/api";

export default async function ProjectPage({ params }: PageProps<"/projects/[id]">) {
  const { id } = await params;
  const res = await fetch(`${API}/api/projects/${encodeURIComponent(id)}`, { cache: "no-store" });
  if (res.status === 404) notFound();
  if (!res.ok) throw new Error(`Backend error ${res.status}`);
  const p: Project = await res.json();
  const titleOnly = p.abstract.split(/\s+/).filter(Boolean).length < 5;

  return (
    <main className="mx-auto w-full max-w-3xl px-4 py-8">
      <Link href="/" className="text-sm underline underline-offset-2">← Back</Link>
      <h1 className="mt-4 text-xl font-semibold">#{p.id} {p.title}</h1>
      <p className="mt-1 text-sm text-zinc-500">
        {p.year} · {p.type} · {p.stream} · semester {p.semester}
      </p>
      <dl className="mt-4 space-y-2 text-sm">
        <div><dt className="inline font-medium">Authors: </dt><dd className="inline">{p.authors.join(", ") || "-"}</dd></div>
        <div><dt className="inline font-medium">Tags: </dt><dd className="inline">{p.tags.join(", ") || "-"}</dd></div>
        {p.duplicates.length > 0 && (
          <div><dt className="inline font-medium">Also uploaded as: </dt><dd className="inline">{p.duplicates.map((d) => `#${d}`).join(", ")}</dd></div>
        )}
      </dl>
      <h2 className="mt-6 font-medium">Abstract</h2>
      <p className="mt-1 leading-relaxed">{titleOnly ? "No abstract in the archive (title only)." : p.abstract}</p>
    </main>
  );
}
