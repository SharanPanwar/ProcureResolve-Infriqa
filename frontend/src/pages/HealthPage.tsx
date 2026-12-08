import { useEffect, useState } from "react";
import { fetchHealth, getApiBaseUrl } from "@/services/api";
import type { HealthResponse } from "@/types/health";

type LoadState = "loading" | "success" | "error";

export default function HealthPage() {
  const [state, setState] = useState<LoadState>("loading");
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;

    async function load() {
      setState("loading");
      setError(null);
      try {
        const result = await fetchHealth();
        if (!cancelled) {
          setHealth(result);
          setState("success");
        }
      } catch (err) {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : "Unknown error");
          setState("error");
        }
      }
    }

    void load();
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <section className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-ink">System health</h1>
        <p className="mt-2 text-slate-600">
          Backend base URL: <code className="rounded bg-slate-200 px-1">{getApiBaseUrl()}</code>
        </p>
      </div>

      {state === "loading" && (
        <p className="rounded-md border border-slate-200 bg-white p-4 text-slate-600">
          Checking API…
        </p>
      )}

      {state === "error" && (
        <p className="rounded-md border border-red-200 bg-red-50 p-4 text-red-700">
          {error ?? "Health check failed"}
        </p>
      )}

      {state === "success" && health && (
        <dl className="grid gap-3 rounded-md border border-slate-200 bg-white p-4 sm:grid-cols-2">
          <div>
            <dt className="text-xs uppercase tracking-wide text-slate-500">Status</dt>
            <dd className="font-medium text-ink">{health.status}</dd>
          </div>
          <div>
            <dt className="text-xs uppercase tracking-wide text-slate-500">Database</dt>
            <dd className="font-medium text-ink">{health.database}</dd>
          </div>
          <div>
            <dt className="text-xs uppercase tracking-wide text-slate-500">Service</dt>
            <dd className="font-medium text-ink">{health.service}</dd>
          </div>
          <div>
            <dt className="text-xs uppercase tracking-wide text-slate-500">Environment</dt>
            <dd className="font-medium text-ink">{health.environment}</dd>
          </div>
          <div className="sm:col-span-2">
            <dt className="text-xs uppercase tracking-wide text-slate-500">Timestamp</dt>
            <dd className="font-medium text-ink">{health.timestamp}</dd>
          </div>
        </dl>
      )}
    </section>
  );
}
