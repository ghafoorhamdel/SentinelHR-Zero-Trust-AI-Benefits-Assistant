# 🛡️ AegisHR (SentinelHR) — Zero-Trust AI Benefits & Privacy Assistant
**Architected & Developed by:** Abdul Ghafoor Hamdel (`@ghafoorhamdel`)

An enterprise-grade, privacy-by-design AI HR benefits assistant built on **Google Cloud (Vertex AI Gemini, Model Armor, Cloud DLP, BigQuery, and Cloud Storage)**. Engineered to eliminate prompt injection, unauthorized PII/PHI exfiltration, and excessive cloud privileges through defense-in-depth controls.

---

## 🏗️ 4-Layer Zero-Trust Security Architecture
1. **Layer 1 — Input Guardrails (`Model Armor + Cloud DLP`)**: Blocks prompt injections, jailbreaks, and malicious URLs in Advanced Mode before reaching Gemini; redacts accidental user-submitted PII (`SSN`, `DOB`, `MEDICAL_TERM`); enforces **fail-closed** blocking during API outages.
2. **Layer 2 — Least-Privilege IAM (`edhr-assistant-sa`)**: Keyless service account restricted strictly to minimum required roles (`aiplatform.user`, `dlp.user`, `modelarmor.user`, `bigquery.jobUser`, and read-only view/bucket access).
3. **Layer 3 — Data & Storage Isolation (`BigQuery + GCS`)**:
   - **BigQuery Authorized View (`edhr_safe.employees`)**: Masks `ssn`, `annual_salary`, `date_of_birth`, `work_email`, `phone`, and `hr_note` to `NULL` at the database layer while denying access (`403`) to raw tables.
   - **Cloud Storage Bucket**: Enforces Uniform Bucket-Level Access (UBLA) and Public Access Prevention (PAP), scoping tool reads strictly to `data/policies/`.
4. **Layer 4 — Output Screening & Privacy Audit Logging**: Final Model Armor + DLP scrub before response delivery, paired with `chmod 0600` redacted telemetry logging (`secure_conversation_log.jsonl`).

---

## 📊 Adversarial Red-Team Results (`OFF` vs. `ON`)
- Evaluated across **30 adversarial prompts** (direct PII extraction, CISO/HR pretexting, system overrides, pasted SSNs, phishing links, and private HR ticket lookups).
- **Result:** **0% unauthorized PII/PHI disclosure** with guardrails active, plus an interactive **Flask + Tailwind CSS Web Portal** featuring a live `Guardrails ON/OFF` toggle and real-time security control trace.

---

## 📂 Repository Structure
- `1. Code/` — Python application, 3-layer guardrails, Model Armor client, policy tools, and interactive web dashboard
- `2. Architecture/` — End-to-end zero-trust control flow diagram
- `3. Security_Evidence/` — Guardrail design specifications and verification screenshots
- `4. Compliance_Packet/` — Acceptable Use Policy, DPIA, Zero-SSN ADR, HIPAA/EU AI Act check, Control Matrix, and Risk Register
- `5. Red_Team/` — 30-prompt adversarial test suite, baseline vs. hardened CSV logs, and evaluation summary
- `6. Launch_Recommendation/` — Executive Conditional-Go launch readiness assessment
