# Alert triage playbook

## First-pass triage

1. Read the alert title, rule ID, severity, timestamp, and agent.
2. Identify the affected host and account.
3. Confirm the event details in the original Windows event.
4. Search a reasonable time window around the event.
5. Correlate related events from the same host, account, and source.
6. Check asset criticality and whether the activity is expected.
7. Document evidence, confidence, and next action.

## Failed logon (Windows Event ID 4625)

Capture:
- Target account and domain
- Source workstation/IP (if logged)
- Logon type
- Failure status/substatus
- Count and time interval
- Whether a successful logon followed

Do not automatically label a few failed logons as brute force. Consider mistyped passwords, stale service credentials, scheduled tasks, and legitimate administrative activity.

## Successful logon (Windows Event ID 4624)

Review:
- Account and logon type
- Source address/workstation
- Time and endpoint
- Whether it followed repeated failures
- Whether the account normally logs in from that source

## PowerShell process (Sysmon Event ID 1)

Review:
- Full command line
- Parent process and process tree
- User context
- File path and hash (if available)
- Whether the command is expected and approved

A PowerShell process alone is not malicious. Validate the command and surrounding activity.
