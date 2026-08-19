"use client";

import { useEffect, useState } from "react";
import { apiGet } from "@/lib/api";
import type { ConnectionState, HealthResponse } from "@/types/health";
import { StatusRow } from "@/components/common/StatusRow";

export default function Home() {
  const [backendState, setBackendState] = useState<ConnectionState>("checking");
  const [dbState, setDbState] = useState<ConnectionState>("checking");

  useEffect(() => {
    let cancelled = false;

    async function checkHealth() {
      try {
        const data = await apiGet<HealthResponse>("/health");
        if (cancelled) return;
        setBackendState("connected");
        setDbState(data.database === "connected" ? "connected" : "disconnected");
      } catch {
        if (cancelled) return;
        setBackendState("disconnected");
        setDbState("disconnected");
      }
    }

    checkHealth();
    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <main className="min-h-screen flex flex-col items-center justify-center gap-6 px-6 text-center">
      <div>
        <h1 className="text-4xl font-bold tracking-tight">CareerLens</h1>
        <p className="mt-2 text-slate-600 leading-relaxed">
          See your career.
          <br />
          Build your path.
          <br />
          Find your future.
        </p>
      </div>

      <div className="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white px-6 py-4 shadow-sm w-72">
        <StatusRow label="Backend" state={backendState} />
        <StatusRow label="Database" state={dbState} />
      </div>
    </main>
  );
}
