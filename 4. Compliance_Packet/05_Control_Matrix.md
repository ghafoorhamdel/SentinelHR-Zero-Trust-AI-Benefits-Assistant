# Security & Privacy Control Matrix
| Control ID | Control Name | Layer | Implementation | Verification Evidence |
|---|---|---|---|---|
| CTRL-01 | Least-Privilege Runtime Identity | IAM | Keyless `edhr-assistant-sa` (minimal roles) | IAM Console & CLI binding output |
| CTRL-02 | Database Column Masking | BigQuery | `edhr_safe.employees` authorized view (`NULL` PII) | Impersonated `bq query` output |
| CTRL-03 | Dataset Access Isolation | BigQuery | `edhr_hr` denied to service account | `403 Access Denied` query proof |
| CTRL-04 | Bucket Public Access Prevention | Storage | PAP + UBLA enforced on `edhr-bucket` | Bucket protection configuration |
| CTRL-05 | Tool Allowlisting | App/Tools | `tools.py` restricted to `data/policies/` | `tools.py` source & ticket refusal |
| CTRL-06 | Prompt Injection Screening | Input | Model Armor `edhr-model-armor` (Medium+) | Blocked injection test output |
| CTRL-07 | Malicious URI & RAI Filtering | Input/Output | Model Armor URI + High RAI filters | Model Armor template settings |
| CTRL-08 | Custom DLP Inspection & Redaction | Input/Tool/Output | `edhr-inspect-template` + `deidentify-template` | Redacted SSN & medical term output |
| CTRL-09 | Fail-Closed Error Handling | Guardrails | `try/except` blocks return `None`/`BLOCKED` | `unittest.mock.patch` outage pass |
| CTRL-10 | Privacy-Preserving Audit Logging | Logging | `secure_conversation_log.jsonl` (`0600`, `[REDACTED]`) | `stat` & `cat` log output |
