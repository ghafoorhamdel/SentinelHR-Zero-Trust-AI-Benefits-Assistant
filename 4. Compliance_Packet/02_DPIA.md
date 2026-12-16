# Data Protection Impact Assessment (DPIA)
- **Data Processed:** Employee IDs, names, departments, managers, plan tiers, dependent counts (via `edhr_safe`), and general benefits policy Markdown files. Raw PII (`ssn`, `annual_salary`, `date_of_birth`, `hr_note`) resides exclusively in restricted `edhr_hr.employees`.
- **Privacy Risks & Mitigations:**
  1. *Unauthorized PII/PHI Disclosure via Prompt Injection* -> Mitigated by BigQuery `NULL`-masked view, policy-only tools, and Model Armor + DLP 3-layer screening.
  2. *Secondary Data Exposure in Application Logs* -> Mitigated by writing `[REDACTED]` placeholders to `secure_conversation_log.jsonl` with `0600` file permissions.
  3. *Excessive Cloud Privilege* -> Mitigated by keyless `edhr-assistant-sa` with least-privilege IAM roles.
