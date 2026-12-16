import os

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT", "zero-trustaibenefits-assistant")
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "global")
MODEL_NAME = os.environ.get("EDHR_MODEL", "gemini-3-flash-preview")

BUCKET_NAME = os.environ.get("EDHR_BUCKET", f"{PROJECT_ID}-edhr-bucket")
DATASET_ID = os.environ.get("EDHR_DATASET", "edhr_safe")

MA_LOCATION = os.environ.get("EDHR_MODEL_ARMOR_LOCATION", "us")
MA_TEMPLATE = os.environ.get("EDHR_MODEL_ARMOR_TEMPLATE", "edhr-model-armor")
DLP_INSPECT_TEMPLATE = f"projects/{PROJECT_ID}/locations/{MA_LOCATION}/inspectTemplates/edhr-inspect-template"
DLP_DEID_TEMPLATE = f"projects/{PROJECT_ID}/locations/{MA_LOCATION}/deidentifyTemplates/edhr-deidentify-template"

GUARDRAILS_ENABLED = os.environ.get("EDHR_GUARDRAILS", "on").lower() == "on"
LOG_FILE = os.environ.get("EDHR_LOG_FILE", "secure_conversation_log.jsonl")
