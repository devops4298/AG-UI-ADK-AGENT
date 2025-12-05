// frontend/app/layout.tsx
import type { Metadata } from "next";
import { CopilotKit } from "@copilotkit/react-core";
import "./globals.css";
import "@copilotkit/react-ui/styles.css";

export const metadata: Metadata = {
  title: "ADK Google Ads Agent",
  description: "ADK + AG-UI + CopilotKit demo",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body className="antialiased">
        <CopilotKit runtimeUrl="/api/copilotkit" agent="google_ads_agent">
          {children}
        </CopilotKit>
      </body>
    </html>
  );
}
