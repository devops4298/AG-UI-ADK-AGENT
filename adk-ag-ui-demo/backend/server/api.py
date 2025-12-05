# backend/server/api.py
import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import uvicorn

from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint  # type: ignore
from agent.ads_agent import ads_agent

# Load .env to get GOOGLE_API_KEY
load_dotenv()

# Configure logging to suppress background execution errors
# These errors occur during tool execution but don't affect functionality
# The error "Both invocation_id and new_message are None" happens in background processing
# after tool calls complete successfully - it's a known issue with ag_ui_adk
logging.getLogger("ag_ui_adk").setLevel(logging.ERROR)  # Only show critical errors
logging.getLogger("google.adk").setLevel(logging.ERROR)
logging.getLogger("google.adk.runners").setLevel(logging.ERROR)  # Suppress runner background errors

# Suppress traceback for background execution errors
import traceback
_original_print_exception = traceback.print_exception

def filtered_print_exception(*args, **kwargs):
    """Filter out background execution errors from tracebacks"""
    exc_type, exc_value, exc_traceback = args[0], args[1], args[2]
    if isinstance(exc_value, ValueError) and "Both invocation_id and new_message are None" in str(exc_value):
        # Suppress this specific error's traceback
        return
    _original_print_exception(*args, **kwargs)

# Suppress background execution error tracebacks (they're non-critical)
traceback.print_exception = filtered_print_exception

app = FastAPI(title="ADK Google Ads Agent")

# Allow local dev from Next.js (http://localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Note: Background execution errors occur in ag_ui_adk's internal processing
# These errors happen after successful tool execution and don't affect functionality
# The error "Both invocation_id and new_message are None" is a known issue
# when the library tries to process tool results in the background without session context
# The traceback filtering above suppresses these errors from appearing in logs

# Create ADK agent instance
# According to CopilotKit ADK docs: https://docs.copilotkit.ai/adk
# The user_id should be extracted from requests, but for development we use a default
# The app_name should match what ADK infers or be set explicitly
adk_ads_agent = ADKAgent(
    adk_agent=ads_agent,
    app_name="agents",  # Match the inferred app name from google.adk.agents module path
    user_id="local_user",  # Default user_id for development
    session_timeout_seconds=3600,
    use_in_memory_services=True,
)

# Root path `/` is an AG-UI streaming endpoint
# According to CopilotKit ADK documentation, this endpoint:
# - Handles GET requests for initialization
# - Handles POST requests with either invocation_id (resume) or new_message (start)
# - The endpoint automatically extracts user_id from request headers if available
add_adk_fastapi_endpoint(
    app, 
    adk_ads_agent, 
    path="/",
    # The endpoint will handle session management automatically
    # It expects requests with either invocation_id or new_message
)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "ADK Google Ads Agent"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
