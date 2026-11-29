# GitHub First CI templates — Revision 4 candidate

Standalone, free-tier-first reusable workflow candidate. No GitLab dependency. No release writer is enabled.

## Contracts

- python-quality.yml: caller supplies scripts/ci_quality.py, which installs declared dependencies and runs all mandatory lint/tests/smoke checks.
- portable-package.yml: project implements ci_package.py and ci_verify.py; builds on standard Ubuntu, validates exact SHA and label, generates a manifest and digests. Artifact upload is disabled by default; opt in only after free storage and billing safety are confirmed.
- native-package.yml: opt-in candidate, fixed standard macOS/Windows labels; caller must implement native build and verify scripts. Not yet tested on native runners.
- release-validation.yml: read-only exact main CI-run evidence validation. Not release authorization; human gate, authenticated artifact retrieval, final promotion and publisher remain gated.
- template-tests.yml: structural contract tests on PR/main.

Pin the central template to a reviewed 40-character commit SHA. Keep Actions read-only except separately approved protected publisher. No payment method, paid overage, larger runners, automatic public conversion, or paid-plan dependency. Verify free eligibility and billing limits before metered execution. Do not modify existing GitLab resources.
