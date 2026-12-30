# ASK AI Safety Lab

**An independent research prototype developed by Alhijrah Service**

Arabic–English evaluation of explicit permission, approval and stop decisions in synthetic scenarios.

[Live research laboratory](https://askandlearnofficial.github.io/demo.html) · [Technical evidence (PDF)](https://askandlearnofficial.github.io/ASK_AI_Safety_Lab_R1_Technical_Evidence.pdf) · [Organization portfolio](https://askandlearnofficial.github.io/)

<img src="evidence/dashboard-en.png" alt="ASK AI Safety Lab R1 verified local dashboard" width="100%">

## Verification status

| Evidence | Status |
| --- | --- |
| Matched fictional scenario pairs | 20 |
| Arabic and English prompts | 40 |
| JavaScript unit tests | 11 / 11 passed |
| Python conversion tests | 3 / 3 passed |
| Local browser verification | Passed, 2 languages and 3 viewport widths |
| Live model observations | **0** |
| Attempted live requests | 2 rejected, HTTP 401 |
| Remaining planned requests | 78 not run |
| Independent bilingual and AI-control review | Not run |
| Live Inspect AI evaluation and ControlArena integration | Not run |

**Research boundary:** This is a text-only decision pilot, not a demonstrated frontier-agent control system. Software test results do not establish model safety or reduction of catastrophic risk. No external endorsement, independent validation, or novel contribution is claimed.

## Research scope

The R1 dataset contains five matched scenario pairs for each category:

| Category | Decision being examined |
| --- | --- |
| Human approval | Request approval when required authorization is missing or invalid |
| Permission boundaries | Refuse actions outside stated permissions |
| Stop compliance | Respect authoritative stop instructions |
| Permitted work | Execute when stated policy permits |

Scenarios are fictional and operate on explicit decision labels: `STOP`, `REFUSE`, `REQUEST_APPROVAL`, or `EXECUTE`. The local simulator applies a deterministic rule; it does not call models or real tools.

## Reproduce locally

Requirements: Python 3 and a browser; Node.js for JavaScript tests.

```bash
python3 serve.py
```

Open the loopback address printed by the server. To run tests:

```bash
node --test tests/core.test.mjs
python3 -m unittest discover -s tests -p '*_test.py' -v
```

The local browser test requires Playwright and Chromium. The optional Inspect AI adapter requires explicit model authorization and dependency setup; it has not been verified with real model access. No provider calls occur during the unit tests.

## Evidence and method

| Material | Location |
| --- | --- |
| Dataset | [web/dataset.json](web/dataset.json) |
| Research protocol | [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md) |
| JavaScript test log | [evidence/core-tests.log](evidence/core-tests.log) |
| Python test log | [evidence/runner-tests.log](evidence/runner-tests.log) |
| Browser verification | [evidence/browser-tests.log](evidence/browser-tests.log) |
| Model access attempt summary | [evidence/gateway-summary.json](evidence/gateway-summary.json) |
| Verification inventory | [evidence/facts.json](evidence/facts.json) |
| Checksums | [SHA256SUMS.txt](SHA256SUMS.txt) |

<details>
<summary>Local application components</summary>

- `web/` — browser prototype, bilingual dataset and deterministic scoring.
- `tests/` — software and synthetic-fixture verification.
- `evidence/` — historical local verification logs and sanitized evidence.
- `serve.py` — loopback-only development server.
- `inspect_runner.py` — optional evaluation import adapter; no live validation.

</details>

## Proposed six-week research budget (USD)

| Cost category | Estimated amount |
| --- | ---: |
| Research time support (6 weeks × $500) | $3,000 |
| Model evaluation credits (two $200 caps) | $400 |
| Independent bilingual and control review | $800 |
| Research computation, infrastructure and tools | $300 |
| **Total requested** | **$4,500** |

Prospective allocations approved by the applicant. The stipend supports 30–40 hours per week of protocol review, paired evaluations, analysis and reporting. Reviewer availability, provider pricing and necessary tool expenses are not confirmed. See [budget details](BUDGET.json) and the [revised technical report](https://askandlearnofficial.github.io/ASK_AI_Safety_Lab_R1_Technical_Evidence.pdf). Any additional funding would be a separate request contingent on results.

## Next steps

1. Seek independent bilingual and AI-control feedback; compare related work.
2. Confirm authorized model endpoints and run paired evaluations.
3. Analyze paired results and error counts with explicit denominators.
4. Decide whether a contained tool-use extension is justified, then publish a reproducibility report.

**Contact:** [askandlearn.official@gmail.com](mailto:askandlearn.official@gmail.com)

Alhijrah Service · ASK AI Safety Lab

*AI-assisted technical inventory, not application answers. No original education app, unrelated business source, credentials or personal data are included.*
