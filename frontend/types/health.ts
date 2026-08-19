export type HealthResponse = {
  status: string;
  service: string;
  database: "connected" | "disconnected";
};

export type ConnectionState = "checking" | "connected" | "disconnected";
