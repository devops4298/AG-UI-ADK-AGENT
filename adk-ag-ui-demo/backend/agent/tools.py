# backend/agent/tools.py
from typing import List
from google.adk.tools import FunctionTool

def suggest_keywords(product: str, audience: str) -> List[str]:
    """Suggest Google Ads keywords for a product and audience."""
    # Simple deterministic stub – replace with real logic
    base = product.lower()
    aud = audience.lower()
    return [
        f"{base} for {aud}",
        f"buy {base} online",
        f"{base} discounts for {aud}",
        f"best {base} for {aud}",
    ]

suggest_keywords_tool = FunctionTool(suggest_keywords)

