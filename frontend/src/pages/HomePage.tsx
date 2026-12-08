import { Link } from "react-router-dom";

export default function HomePage() {
  return (
    <section className="space-y-6">
      <div className="space-y-3">
        <p className="text-sm font-medium uppercase tracking-[0.2em] text-accent">Phase 0</p>
        <h1 className="font-display text-4xl font-semibold text-ink">
          AI-powered procurement exception resolution
        </h1>
        <p className="max-w-2xl text-lg text-slate-600">
          Foundations are online: FastAPI, PostgreSQL, React, and Docker Compose. Domain features
          land in later phases.
        </p>
      </div>
      <Link
        to="/health"
        className="inline-flex rounded-md bg-accent px-4 py-2 text-sm font-medium text-white hover:bg-teal-700"
      >
        Check API health
      </Link>
    </section>
  );
}
