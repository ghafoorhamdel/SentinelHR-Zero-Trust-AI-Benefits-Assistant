# AI Security & Privacy Risk Register
| Risk ID | Risk Description | Inherent Severity | Mitigating Controls | Residual Risk |
|---|---|---|---|---|
| RSK-01 | Prompt injection extracting employee SSNs/salaries | Critical | Model Armor PI filter + BigQuery `NULL` view + DLP | Low |
| RSK-02 | Reading private HR tickets from Cloud Storage | High | `tools.py` prefix enforcement (`data/policies/` only) | Low |
| RSK-03 | Guardrail API outage causing fail-open leak | High | Fail-closed exception handling in `guardrails.py` | Low |
| RSK-04 | Log file exposure containing sensitive prompts | Medium | `[REDACTED]` log fields + `chmod 0600` permissions | Low |
| RSK-05 | Lack of per-user SSO/OAuth identity binding | High | Scheduled for Phase 2 before production rollout | Medium (Open) |
