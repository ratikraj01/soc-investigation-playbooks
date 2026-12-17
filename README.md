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
