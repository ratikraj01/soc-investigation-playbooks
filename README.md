# SOC Investigation Playbooks

Reusable workflows for consistent alert triage, evidence collection, incident investigation and reporting.

## Starter playbook: suspicious authentication

1. Confirm alert logic, time range and source event availability.
2. Identify account, source, destination and logon type.
3. Compare failures, successes and privilege events against baseline.
4. Correlate endpoint, identity and network evidence where available.
5. Assess scope, confidence, possible impact and alternative explanations.
6. Escalate and recommend containment according to authorized procedures.
7. Record disposition, evidence references and follow-up actions.

## Incident report template

- Executive summary
- Alert context and timeline (UTC)
- Affected entities and evidence references
- Investigation findings and confidence
- Scope, impact and recommended actions
- Lessons learned and detection improvements

## Roadmap

- [ ] Phishing triage
- [ ] Suspicious PowerShell
- [ ] Account compromise
- [ ] Endpoint malware alert

Examples are for defensive training. Never publish confidential incident evidence.

## Reproducible offline demo

[View the implementation and self-tests](demo.py). Requires Python 3.10+; no third-party packages, external services or API keys.

```bash
python demo.py
python demo.py --self-test
```

**Observed result:** The demo generates a Markdown triage report for one failed logon followed by a successful logon for the same test account; the report explicitly avoids claiming compromise.

**Validation:** 4 automated self-tests passed locally using Python 3.12 with synthetic fixtures. The demo also ran successfully.

**Scope:** AI-assisted educational implementation. Review before operational use; the broader portfolio roadmap remains in progress.
