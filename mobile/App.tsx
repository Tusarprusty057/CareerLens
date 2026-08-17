import { useEffect, useState } from "react";
import { SafeAreaView, StyleSheet, Text, View } from "react-native";
import Constants from "expo-constants";
import { StatusBar } from "expo-status-bar";

type ConnectionState = "checking" | "connected" | "disconnected";

// Android emulators can't reach the host machine via "localhost" — use
// 10.0.2.2 there. On a physical device, point this at your machine's LAN IP.
const API_BASE_URL: string =
  (Constants.expoConfig?.extra?.apiBaseUrl as string | undefined) ??
  "http://10.0.2.2:8000";

export default function App() {
  const [backendState, setBackendState] = useState<ConnectionState>("checking");
  const [dbState, setDbState] = useState<ConnectionState>("checking");

  useEffect(() => {
    let cancelled = false;

    async function checkHealth() {
      try {
        const res = await fetch(`${API_BASE_URL}/health`);
        if (!res.ok) throw new Error("bad response");
        const data = await res.json();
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
    <SafeAreaView style={styles.container}>
      <StatusBar style="auto" />
      <Text style={styles.title}>CareerLens</Text>
      <Text style={styles.subtitle}>
        See your career. Build your path. Find your future.
      </Text>

      <View style={styles.card}>
        <StatusRow label="Backend" state={backendState} />
        <StatusRow label="Database" state={dbState} />
      </View>
    </SafeAreaView>
  );
}

function StatusRow({ label, state }: { label: string; state: ConnectionState }) {
  const color =
    state === "connected" ? "#059669" : state === "checking" ? "#94a3b8" : "#dc2626";
  const text =
    state === "connected" ? "Connected" : state === "checking" ? "Checking..." : "Disconnected";

  return (
    <View style={styles.row}>
      <Text style={styles.rowLabel}>{label}:</Text>
      <Text style={[styles.rowValue, { color }]}>{text}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
    backgroundColor: "#f8fafc",
    padding: 24,
  },
  title: { fontSize: 32, fontWeight: "700", color: "#0f172a" },
  subtitle: { marginTop: 8, color: "#475569", textAlign: "center" },
  card: {
    marginTop: 24,
    width: "100%",
    borderRadius: 12,
    borderWidth: 1,
    borderColor: "#e2e8f0",
    backgroundColor: "#ffffff",
    padding: 16,
    gap: 8,
  },
  row: { flexDirection: "row", justifyContent: "space-between" },
  rowLabel: { fontWeight: "600", color: "#334155" },
  rowValue: { fontWeight: "700" },
});
