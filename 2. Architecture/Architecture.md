# AegisHR (SentinelHR) - End-to-End Zero-Trust Architecture
**Architected & Developed by:** Abdul Ghafoor Hamdel

1. **Layer 1 - Input Guardrails (`guardrails.py -> check_input`)**: Google Cloud Model Armor (Advanced Mode) blocks prompt injections, jailbreaks, malicious URLs, and harmful content; Cloud DLP scrubs accidental user PII; fail-closed handler blocks requests on API error.
2. **Layer 2 - Least-Privilege Orchestration (`assistant.py` + Gemini)**: Runs under keyless service account `edhr-assistant-sa` with hardened system instructions and policy-only tools.
3. **Layer 3 - Data & Storage Isolation (`edhr_safe.employees` + Private GCS)**: BigQuery authorized view casts `ssn`, `annual_salary`, `date_of_birth`, `work_email`, `phone`, and `hr_note` to `NULL` (`edhr_hr` returns `403 Access Denied`). GCS enforces UBLA + PAP and restricts reads to `data/policies/`. `filter_tool_result()` scrubs tool output via DLP.
4. **Layer 4 - Output Guardrails & Audit Logging (`check_output`)**: Final Model Armor + DLP scrub before user display; telemetry logged to `secure_conversation_log.jsonl` (`chmod 0600`, payloads `[REDACTED]`).
