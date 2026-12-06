"""
Hack Club AI API Client (OpenAI-compatible proxy).
Credentials are read exclusively from Hugging Face Spaces Secrets.
"""

import json
import logging
import re
from typing import Any, Dict, List

import requests

from config import (
    HACKCLUB_AI_BASE_URL,
    HACKCLUB_AI_DEFAULT_MODEL,
    get_hf_space_secret,
    is_hf_spaces,
)

logger = logging.getLogger(__name__)


def _strip_json_fences(text: str) -> str:
    """Remove optional markdown code fences around a JSON payload."""
    cleaned = text.strip()
    match = re.match(r"^```(?:json)?\s*\n?(.*?)\n?```$", cleaned, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return cleaned


def get_hackclub_status() -> Dict[str, Any]:
    """Return non-sensitive status of Hack Club AI availability."""
    in_spaces = is_hf_spaces()
    has_key = bool(get_hf_space_secret("HACKCLUB_AI_API_KEY"))
    return {
        "in_hf_spaces": in_spaces,
        "configured": in_spaces and has_key,
    }


def call_hackclub_chat(
    messages: List[Dict[str, Any]],
    temperature: float = 0.1,
    timeout: int = 60,
) -> Dict[str, Any]:
    """
    Send a chat completion request to Hack Club AI API and parse structured JSON.
    Uses HACKCLUB_AI_API_KEY exclusively from Hugging Face Spaces Secrets.
    """
    if not is_hf_spaces():
        return {
            "error": (
                "Hack Club AI API secret (HACKCLUB_AI_API_KEY) is only available "
                "when running inside Hugging Face Spaces."
            )
        }

    api_key = get_hf_space_secret("HACKCLUB_AI_API_KEY")
    if not api_key:
        return {
            "error": (
                "HACKCLUB_AI_API_KEY is not configured. Add it under "
                "Hugging Face Spaces Settings -> Secrets."
            )
        }

    model = get_hf_space_secret("HACKCLUB_AI_MODEL", HACKCLUB_AI_DEFAULT_MODEL) or HACKCLUB_AI_DEFAULT_MODEL
    endpoint = f"{HACKCLUB_AI_BASE_URL.rstrip('/')}/chat/completions"

    payload: Dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "response_format": {"type": "json_object"},
    }

    try:
        resp = requests.post(
            endpoint,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=timeout,
        )

        # Fallback if selected upstream model does not support response_format
        if resp.status_code == 400:
            payload.pop("response_format", None)
            resp = requests.post(
                endpoint,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json=payload,
                timeout=timeout,
            )

        resp.raise_for_status()
        data = resp.json()
        choices = data.get("choices") or []
        if not choices:
            return {"error": "Hack Club AI API returned an empty response."}

        raw_text = (choices[0].get("message", {}).get("content") or "").strip()
        try:
            parsed = json.loads(_strip_json_fences(raw_text))
            if isinstance(parsed, dict):
                parsed["raw_response"] = raw_text
                return parsed
        except json.JSONDecodeError:
            pass

        return {
            "threat_detected": False,
            "threat_types": ["Unknown (JSON Parsing Failed)"],
            "analysis": "The AI backend did not return valid JSON.",
            "recommended_action": "Please manually review the raw output below.",
            "raw_response": raw_text,
        }
    except requests.RequestException as e:
        logger.error("Hack Club AI API request failed: %s", type(e).__name__)
        return {"error": f"Hack Club AI API request failed: {type(e).__name__}"}
    except Exception as e:
        logger.error("Unexpected Hack Club AI API error: %s", type(e).__name__)
        return {"error": f"Hack Club AI API error: {str(e)}"}
