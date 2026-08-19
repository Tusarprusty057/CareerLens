import type { ConnectionState } from "@/types/health";

export function StatusRow({
  label,
  state,
}: {
  label: string;
  state: ConnectionState;
}) {
  const color =
    state === "connected"
      ? "text-emerald-600"
      : state === "checking"
        ? "text-slate-400"
        : "text-red-600";

  const text =
    state === "connected"
      ? "Connected"
      : state === "checking"
        ? "Checking..."
        : "Disconnected";

  return (
    <div className="flex items-center justify-between gap-8 text-sm">
      <span className="font-medium text-slate-700">{label}:</span>
      <span className={`font-semibold ${color}`}>{text}</span>
    </div>
  );
}
