# Security Policy

## Scope

This policy applies to **Project TIGER** (*Transcriptomic & Immune Gut Evaluation Reproducible*), maintained at `https://github.com/M0ht3p/ProjectTIGER`[cite: 1]. Because this is a research codebase for analyzing public transcriptomic and immune gene-expression data in Python, security concerns typically involve:

* Unintended inclusion of restricted, identifiable, or non-public data (for example, in `data/raw` or committed outputs)
* Unsafe or unpinned dependencies in `requirements.txt` or code execution risks in scripts under `src/`
* Exposed credentials, tokens, or local paths in code, notebooks, or commit history[cite: 1]

---

## Reporting a Vulnerability or Data Issue

If you discover a security vulnerability, an exposed secret, or accidental inclusion of private or restricted data:

1. **Do not** open a public issue with sensitive details, credentials, or restricted data.
2. Email `m0ht3p.4kh@proton.me` directly (or contact `@M0ht3p` on GitHub at `https://github.com/M0ht3p` if preferred).
3. Include a clear summary of the issue, affected files or scripts, steps to reproduce (if applicable), and any relevant environment details.

---

## Response & Remediation

* **Acknowledgment:** Reports will be acknowledged as soon as practical.
* **Assessment & Fix:** The maintainer will verify the report, assess risk (including whether any restricted data or secrets were committed), and prepare a fix or data removal/rotation step.
* **Disclosure:** Please allow reasonable time to address the issue before sharing details publicly, especially if restricted data or active credentials are involved.

---

## Data & Dependency Hygiene for Contributors

* **Public data only:** Keep `data/raw` and tracked files limited to public datasets permitted under their respective terms and `.gitignore` rules
* **No secrets in git:** Never commit API keys, tokens, passwords, or local system paths containing sensitive identifiers
* **Dependency changes:** When updating `requirements.txt`, check for known vulnerabilities and verify compatibility before merging[cite: 1]
