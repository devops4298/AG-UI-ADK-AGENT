// frontend/app/page.tsx
"use client";

import { useState } from "react";
import {
  CopilotSidebar,
  CopilotKitCSSProperties,
} from "@copilotkit/react-ui";
import { useCoAgent, useCopilotAction } from "@copilotkit/react-core";

type AgentState = {
  suggestedKeywords: string[];
};

function AdsDashboard({ themeColor }: { themeColor: string }) {
  const { state, setState } = useCoAgent<AgentState>({
    name: "google_ads_agent",
    initialState: {
      suggestedKeywords: [],
    },
  });

  useCopilotAction({
    name: "render_keywords",
    description: "Render a list of suggested Google Ads keywords.",
    parameters: [{ name: "keywords", type: "string[]", required: true }],
    render: ({ args }) => {
      const keywords = (args as { keywords?: string[] })?.keywords || [];
      return (
        <div className="mt-4">
          <h2 className="font-semibold mb-2 text-lg">Suggested Keywords</h2>
          <ul className="list-disc list-inside space-y-1">
            {keywords.map((kw, i) => (
              <li key={i}>{kw}</li>
            ))}
          </ul>
        </div>
      );
    },
  });

  return (
    <div
      style={{ "--copilot-kit-primary-color": themeColor } as CopilotKitCSSProperties}
      className="min-h-screen flex items-center justify-center bg-slate-900 text-white"
    >
      <div className="bg-slate-800/70 p-6 rounded-xl shadow-lg w-full max-w-2xl">
        <h1 className="text-2xl font-bold mb-4">
          Google Ads Agent Dashboard
        </h1>
        <p className="text-sm text-slate-300 mb-4">
          Ask the assistant to suggest keywords for your product and audience.
        </p>
        <div className="space-y-2 mt-4">
          {state.suggestedKeywords?.map((kw, idx) => (
            <div
              key={idx}
              className="bg-slate-700/70 px-3 py-2 rounded-md flex justify-between items-center group"
            >
              <span>{kw}</span>
              <button
                onClick={() =>
                  setState({
                    ...state,
                    suggestedKeywords: state.suggestedKeywords.filter(
                      (_, i) => i !== idx,
                    ),
                  })
                }
                className="text-xs text-red-300 opacity-0 group-hover:opacity-100 transition-opacity"
              >
                Remove
              </button>
            </div>
          ))}
          {state.suggestedKeywords?.length === 0 && (
            <p className="text-slate-400 text-sm italic">
              No keywords yet. Ask the assistant to generate some.
            </p>
          )}
        </div>
      </div>
    </div>
  );
}

export default function Page() {
  const [themeColor] = useState("#6366f1");

  return (
    <main>
      <AdsDashboard themeColor={themeColor} />
      <CopilotSidebar
        clickOutsideToClose={false}
        defaultOpen={true}
        labels={{
          title: "Google Ads Assistant",
          initial:
            "Describe your product and audience.\n\nExample: \"Suggest keywords for a SaaS testing tool for QA leads\"",
        }}
      />
    </main>
  );
}
