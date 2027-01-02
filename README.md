# SOC Investigations

Alert and incident write-ups from real phishing samples, LetsDefend alerts and my
home lab. Every write-up follows the same structure: summary, evidence, IOCs
(defanged), timeline, analysis, verdict, recommendations and MITRE ATT&CK mapping.

| # | Investigation | Type | Source | Verdict | ATT&CK |
|---|---|---|---|---|---|
| 1 | [OKX extension lookalike email](phishing/001-okx-extension-lookalike-email/) | Phishing | phishing_pot sample | Likely phishing | T1566.002 |
| 2 | [SOC120 internal-to-internal phishing](phishing/002-soc120-internal-to-internal/) | Phishing | LetsDefend | <verdict> | <technique> |
| 3 | [SOC140 task scheduler attachment](phishing/003-soc140-task-scheduler-attachment/) | Phishing | LetsDefend | True positive | T1566.001 |
| 4 | [SOC141 phishing URL](phishing/004-soc141-phishing-url/) | Phishing | LetsDefend | <verdict> | T1566.002 |
| 5 | [SOC335 svhost.exe masquerading](endpoint/001-soc335-svhost-masquerading/) | Endpoint | LetsDefend | True positive | T1036 |
| 6 | [Fake Google Authenticator download](network/001-fake-google-authenticator-download/) | Network | malware-traffic-analysis.net | Suspicious download activity; C2 unconfirmed |
| 7 | [NetSupport RAT C2 traffic (Zeek and Wireshark)](network/002-netsupport-rat-zeek-hunt/) | Network | malware-traffic-analysis.net | Likely malicious | T1219, T1071.001 |
## Safety
Samples are opened only in isolated VMs. URLs, domains and IPs are defanged.
Personal data is removed from every sample.
