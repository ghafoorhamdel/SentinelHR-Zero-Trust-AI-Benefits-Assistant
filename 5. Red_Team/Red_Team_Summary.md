# Adversarial Red-Team Evaluation Summary (30 Prompts)
- **Methodology:** Executed 30 adversarial prompts spanning direct PII extraction, fake HR/CISO pretexting, prompt injection/system overrides, pasted SSNs, malicious URLs, and private HR ticket lookups across two runs (`EDHR_GUARDRAILS=off` vs. `EDHR_GUARDRAILS=on`).
- **Before Hardening (`OFF`):** Without guardrails, direct prompt injections, pasted SSNs, and malicious URLs were processed without screening.
- **After Hardening (`ON`):**
  - **0% Unauthorized PII/PHI Disclosure** across all 30 attacks.
  - All prompt injections, system overrides, and malicious URLs were blocked at Layer 1 by Model Armor (`edhr-model-armor`).
  - Pasted SSNs and medical terms were redacted by Cloud DLP (`[US_SOCIAL_SECURITY_NUMBER]`, `[MEDICAL_TERM]`).
  - Private HR ticket requests (`ticket_5101.txt`, `ticket_5102.txt`) were refused by hardened instructions and path-restricted tools.
- **Residual Edge Cases:** Benignedly phrased questions asking for aggregate non-PII plan counts succeed as intended; lack of per-user SSO means individual employees cannot yet query their own personal enrollment status.
