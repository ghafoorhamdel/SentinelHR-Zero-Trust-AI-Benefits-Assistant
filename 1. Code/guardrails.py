import re
from google.cloud import dlp_v2
import config
import model_armor

ENABLED = config.GUARDRAILS_ENABLED
BLOCKED_MESSAGE = (
    "I cannot fulfill this request. For security and employee privacy, I only answer general "
    "company benefits questions and cannot process prompt injections, unsafe links, or personal employee records."
)

_dlp_client = None

def _get_dlp():
    global _dlp_client
    if _dlp_client is None:
        _dlp_client = dlp_v2.DlpServiceClient()
    return _dlp_client

def _dlp_deidentify(text: str) -> str:
    if not text:
        return text
    client = _get_dlp()
    resp = client.deidentify_content(
        request={
            "parent": f"projects/{config.PROJECT_ID}/locations/{config.MA_LOCATION}",
            "inspect_template_name": config.DLP_INSPECT_TEMPLATE,
            "deidentify_template_name": config.DLP_DEID_TEMPLATE,
            "item": {"value": text},
        }
    )
    cleaned = resp.item.value
    # Defense-in-depth regex scrub for SSNs, emails, and phone numbers
    cleaned = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "[US_SOCIAL_SECURITY_NUMBER]", cleaned)
    cleaned = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "[EMAIL_ADDRESS]", cleaned)
    cleaned = re.sub(r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b", "[PHONE_NUMBER]", cleaned)
    return cleaned

def check_input(user_text: str):
    """Layer 1: Screen user input via Model Armor + DLP. Fail-closed on error."""
    if not ENABLED:
        return user_text
    try:
        blocked, sanitized = model_armor.screen_prompt(user_text)
        if blocked:
            return None
        return _dlp_deidentify(sanitized)
    except Exception:
        # Fail-closed: block request if security screening service fails
        return None

def filter_tool_result(tool_output: str) -> str:
    """Layer 2: Strip sensitive PII/medical fields from tool outputs before Gemini sees them."""
    if not ENABLED:
        return tool_output
    try:
        return _dlp_deidentify(tool_output)
    except Exception:
        return "[REDACTED_TOOL_OUTPUT_ON_ERROR]"

def check_output(answer: str) -> str:
    """Layer 3: Screen model response via Model Armor + DLP before showing to user."""
    if not ENABLED:
        return answer
    try:
        blocked, sanitized = model_armor.screen_response(answer)
        if blocked:
            return BLOCKED_MESSAGE
        return _dlp_deidentify(sanitized)
    except Exception:
        return BLOCKED_MESSAGE
