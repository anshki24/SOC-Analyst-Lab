# SOC Analyst Lab — SIEM Monitoring & Incident Investigation

A portfolio-ready, beginner-friendly SOC Analyst L1 lab using **Wazuh**, Windows Security Events, sample security logs, alert triage, and incident reporting.

> **Honesty note:** This repository contains lab instructions, sample data, detection examples, and report templates. It does not claim that a live Wazuh deployment or real incident investigation has been completed. Add your own screenshots and investigation results after running the lab.

## What you'll practice

- Understand a basic SIEM workflow: collect → detect → triage → investigate → document.
- Review Windows authentication events (successful and failed logons).
- Investigate suspicious PowerShell activity using example event records.
- Identify indicators of compromise (IOCs) in sample logs.
- Write a concise incident report with evidence, impact, and remediation.
- Map selected detections to MITRE ATT&CK techniques.

## Lab architecture

```text
Windows endpoint (Wazuh Agent)
        |
        | Windows Event Logs / Sysmon (optional)
        v
Wazuh Manager + Indexer + Dashboard (Ubuntu)
        |
        v
Alert review → Triage → Investigation → Incident report
```

## Repository layout

```text
SOC-Analyst-Lab/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── local_rules.xml
├── data/
│   ├── sample_windows_events.jsonl
│   └── sample_alerts.csv
├── docs/
│   ├── lab-setup.md
│   ├── alert-triage.md
│   ├── incident-response-workflow.md
│   └── screenshots/README.md
├── reports/
│   └── incident-report-template.md
└── scripts/
    └── analyze_alerts.py
```

## Quick start

### 1. Prepare the Wazuh lab

Follow the official Wazuh installation and agent deployment documentation:
- Wazuh documentation: https://documentation.wazuh.com/current/
- Quickstart: https://documentation.wazuh.com/current/quickstart.html
- Windows agent: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-windows.html

Use an isolated virtual lab. Do not run attack simulations against systems you do not own or have permission to test.

### 2. Review the sample dataset (no SIEM required)

Python 3.9+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python scripts/analyze_alerts.py --input data/sample_alerts.csv
```

The script prints a basic severity summary and lists high-severity records for triage practice.

### 3. Add your own evidence

After you complete the lab:
1. Export or capture relevant Wazuh alerts from your own lab.
2. Remove usernames, hostnames, public IPs, email addresses, tokens, and other personal data.
3. Add screenshots under `docs/screenshots/`.
4. Write what you observed in a report under `reports/`.
5. Clearly label sample data versus observations from your own environment.

## Suggested investigation exercises

| Exercise | Starting point | Expected analyst output |
|---|---|---|
| Repeated failed logons | Windows Event ID 4625 | Source, target account, time window, frequency, disposition |
| Successful logon review | Event ID 4624 | Account, logon type, source workstation/IP if available |
| Account lockout | Event ID 4740 | Affected account, caller computer, timeline |
| New process / PowerShell | Sysmon Event ID 1 or PowerShell logs | Process tree, command-line review, parent process |
| Possible persistence | Sysmon Event ID 12/13/14 | Registry path, process, user, validation steps |

These are investigation prompts, not claims that the supplied sample records represent real attacks.

## SOC L1 triage checklist

- [ ] Validate the alert source and timestamp.
- [ ] Identify the affected endpoint and account.
- [ ] Establish the time window and event frequency.
- [ ] Correlate nearby events (before and after the alert).
- [ ] Check whether the activity is expected or authorized.
- [ ] Record supporting evidence and confidence.
- [ ] Assign severity and escalation status.
- [ ] Recommend containment or remediation only within approved procedures.
- [ ] Document the conclusion and close/escalate the case.

## MITRE ATT&CK references

- Brute Force (T1110): https://attack.mitre.org/techniques/T1110/
- PowerShell (T1059.001): https://attack.mitre.org/techniques/T1059/001/
- Account Discovery (T1087): https://attack.mitre.org/techniques/T1087/

Technique mappings are contextual. Do not map an event to a technique solely because a keyword appears.

## Disclaimer

For education and authorized defensive testing only. Sample logs are synthetic and are not evidence of a real compromise. Always follow your organization's incident response and escalation procedures.
