/**
 * Polls /health and reflects backend + database state in the status
 * panel. Plain fetch, no framework — this is the one dynamic bit of
 * behavior Phase 1 needs.
 */
(function () {
  const POLL_INTERVAL_MS = 15000;

  const backendDot = document.getElementById("backend-dot");
  const backendValue = document.getElementById("backend-value");
  const databaseDot = document.getElementById("database-dot");
  const databaseValue = document.getElementById("database-value");

  function setState(dotEl, valueEl, state, text) {
    dotEl.dataset.state = state;
    valueEl.dataset.state = state;
    valueEl.textContent = text;
  }

  async function checkHealth() {
    try {
      const response = await fetch("/health", { cache: "no-store" });
      if (!response.ok) {
        throw new Error("Non-200 response from /health");
      }
      const data = await response.json();

      // We got a response at all, so the backend itself is up.
      setState(backendDot, backendValue, "online", "Online");

      if (data.database === "connected") {
        setState(databaseDot, databaseValue, "online", "Online");
      } else {
        setState(databaseDot, databaseValue, "offline", "Offline");
      }
    } catch (error) {
      setState(backendDot, backendValue, "offline", "Offline");
      setState(databaseDot, databaseValue, "offline", "Offline");
    }
  }

  checkHealth();
  setInterval(checkHealth, POLL_INTERVAL_MS);
})();
