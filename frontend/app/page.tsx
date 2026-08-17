"use client";

import { useEffect, useState } from "react";

type HealthResponse = {
  status: string;
  service: string;
  database: "connected" | "disconnected";
};

type ConnectionState = "checking" | "connected" | "disconnected";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function Home() {
  const [backendState, setBackendState] = useState<ConnectionState>("checking");
  const [dbState, setDbState] = useState<ConnectionState>("checking");

  useEffect(() => {
    let cancelled = false;

    async function checkHealth() {
      try {
        const res = await fetch(`${API_BASE_URL}/health`);
        if (!res.ok) throw new Error("Backend responded with an error");
        const data: HealthResponse = await res.json();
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
        <p className="mt-2 text-slate-600">
          See your career. Build your path. Find your future.
        </p>
      </div>

      <div className="flex flex-col gap-2 rounded-xl border border-slate-200 bg-white px-6 py-4 shadow-sm">
        <StatusRow label="Backend" state={backendState} />
        <StatusRow label="Database" state={dbState} />
      </div>
    </main>
  );
}

function StatusRow({ label, state }: { label: string; state: ConnectionState }) {
  const color =
    state === "connected"
      ? "text-emerald-600"
      : state === "checking"
        ? "text-slate-400"
        : "text-red-600";

  const text =
    state === "connected" ? "Connected" : state === "checking" ? "Checking..." : "Disconnected";

  return (
    <div className="flex items-center justify-between gap-8 text-sm">
      <span className="font-medium text-slate-700">{label}:</span>
      <span className={`font-semibold ${color}`}>{text}</span>
    </div>
  );
}
