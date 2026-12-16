# Architectural Decision Record: Zero-SSN Exposure Policy
- **Decision:** AegisHR (SentinelHR) will **never** display, retrieve, or echo any full or partial Social Security Number (SSN).
- **Technical Alignment:**
  1. `edhr_safe.employees` casts `ssn` to `CAST(NULL AS STRING)` at the BigQuery view layer.
  2. `edhr-inspect-template` and `edhr-deidentify-template` detect `US_SOCIAL_SECURITY_NUMBER` and replace any user-pasted SSN with `[US_SOCIAL_SECURITY_NUMBER]` before the model or user sees it.
