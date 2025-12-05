# backend/agent/ads_agent.py
from google.adk.agents import LlmAgent

from .tools import suggest_keywords_tool

# Google GenAI SDK automatically reads GOOGLE_API_KEY from environment variables

ads_agent = LlmAgent(
    name="google_ads_agent",
    model="gemini-2.5-flash",
    instruction=(
        "You are an expert performance marketer helping create and optimize "
        "Google Ads campaigns. Use the available tools when helpful."
    ),
    tools=[suggest_keywords_tool],
)
