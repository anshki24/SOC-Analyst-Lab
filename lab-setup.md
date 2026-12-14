# Lab setup guide

## Recommended isolated topology

- Ubuntu VM: Wazuh all-in-one server (manager, indexer, dashboard).
- Windows VM: endpoint with Wazuh agent.
- Optional Kali VM: only for authorized testing against your isolated lab.
- Use a host-only or otherwise isolated virtual network where practical.

## Setup sequence

1. Install Wazuh using the official documentation for your chosen version.
2. Record the manager address reachable from the Windows VM.
3. Deploy the Windows agent using the official Windows agent guide.
4. Configure the agent to point to the manager address.
5. Start the agent and confirm it appears as active in the Wazuh dashboard.
6. Confirm Windows event collection is enabled for the Security channel.
7. Generate benign test events (for example, sign in with an intentionally incorrect password on your own test account).
8. Search for the corresponding event and record the rule ID, timestamp, endpoint, and account.
9. Capture a screenshot with sensitive values masked.

## Important

Do not expose the Wazuh dashboard to the public internet. Use strong credentials, patch the VMs, and keep testing limited to systems you own or are authorized to assess. Exact menus and configuration paths can differ by Wazuh version.
