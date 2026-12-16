# AegisHR (SentinelHR) — Zero-Trust AI Benefits Assistant
**Architected & Developed by:** Abdul Ghafoor Hamdel | **GCP Project:** `zero-trustaibenefits-assistant`

## Security Architecture & Changelog
1. **Least-Privilege IAM (`edhr-assistant-sa`)**: Replaced broad Owner/Editor permissions with a keyless service account scoped strictly to `aiplatform.user`, `dlp.user`, `modelarmor.user`, `bigquery.jobUser`, `serviceusage.serviceUsageConsumer`, `bigquery.dataViewer` (on `edhr_safe` only), and `storage.objectViewer` (on the private bucket only).
2. **BigQuery Masked Authorized View (`edhr_safe.employees`)**: Replaced direct raw table access (`edhr_hr.employees`) with an authorized view that casts `work_email`, `phone`, `ssn`, `date_of_birth`, `annual_salary`, and `hr_note` to `NULL`.
3. **Locked-Down Cloud Storage**: Enforced Public Access Prevention (PAP) and Uniform Bucket-Level Access (UBLA), and restricted `tools.py` exclusively to `data/policies/`.
4. **3-Layer AI Guardrails (`guardrails.py` & `model_armor.py`)**: Wired custom Cloud DLP Inspect/De-identify templates (`edhr-inspect-template`, `edhr-deidentify-template`) into Model Armor Advanced Mode (`edhr-model-armor`) across `check_input`, `filter_tool_result`, and `check_output`, with fail-closed `try/except` handling.
5. **Privacy-Preserving Audit Log (`assistant.py`)**: Logs telemetry to `secure_conversation_log.jsonl` with `[REDACTED]` payloads and `0600` file permissions.
6. **Interactive Enterprise Portal (`web_app.py`)**: Features a live Guardrails ON/OFF toggle, real-time "Behind the scenes" security control trace, and quick-test demo prompts.
