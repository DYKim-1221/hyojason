import { defineConfig, devices } from "@playwright/test";

const address = "http://127.0.0.1:8010";

export default defineConfig({
  testDir: "e2e",
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  use: { ...devices["Pixel 7"], baseURL: address, locale: "ko-KR" },
  webServer: {
    command: "uv run --directory ../server python -m tests.e2e_server",
    url: `${address}/healthz`,
    reuseExistingServer: !process.env.CI,
  },
});
