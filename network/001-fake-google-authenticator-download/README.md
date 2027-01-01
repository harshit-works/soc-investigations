# 001: Fake Google Authenticator Site, Network Investigation

![Type](https://img.shields.io/badge/Type-Network%20forensics-blue?style=flat-square)
![Verdict](https://img.shields.io/badge/Verdict-%3Cverdict%3E-red?style=flat-square)

## Summary
An employee searched for Google Authenticator and downloaded software from a fake site.
Using only the packet capture, I identified the infected Windows client, tied the
download to a fake domain, and traced follow-on encrypted traffic to a second external
server. <One sentence verdict and confidence, once the checks are done.>

## Source and scope
PCAP from malware-traffic-analysis.net (exercise dated <date>). Tools: Wireshark,
VirusTotal. I did not run the downloaded file. The PCAP and file are not included.

## Environment
| Item | Value |
|---|---|
| LAN | 10.1.17.0/24 |
| Domain | bluemoontuesday[.]com |
| Domain controller | 10.1.17.2 |
| Gateway | 10.1.17.1 |

## Findings
| Question | Answer | How I found it |
|---|---|---|
| Infected client IP | 10.1.17.215 | The busiest internal host in Statistics → Endpoints, and the source of the suspicious DNS and HTTP traffic |
| MAC address | 00:d0:b7:26:4a:74 | Source MAC of its DNS query to the local DNS server (the traffic stayed on the LAN, so the Ethernet source is the client) |
| Hostname | DESKTOP-L8C5GSJ | NBNS registrations (the second name, BLUEMOONTUESDAY, is the domain) |
| Username | shutchenson | Kerberos AS-REP/AS-REQ CNameString. The other value, desktop-l8c5gsj$, is the computer account (the $ suffix) |
| Fake site domain | google-authenticator[.]burleson-appliance[.]net | DNS query from the client. Resolved to <IP> in the DNS response |
| Download | `TeamViewr`, about 4.38 MB, HTTP 200, from 5[.]252[.]153[.]241 | HTTP Export Objects |
| Second external server | 45[.]125[.]66[.]32 | TLS Client Hello where the SNI is the IP address, not a hostname |

## Analysis
<Fill in after the three checks:>
- **Domain to download:** <does the DNS answer match 5[.]252[.]153[.]241?>
- **The file:** `file` output <type>, SHA-256 <hash>, VirusTotal <result and date>. A clean
  score is not proof of safety, so I also looked at <details or behavior>.
- **45[.]125[.]66[.]32:** <timing after the download, certificate, reputation>. I treat it as
  <C2 candidate / confirmed C2> because <reason>.

## Evidence
![Endpoints](evidence/01-endpoints.png)
![DNS query and response](evidence/02-dns-fake-domain.png)
![NBNS hostname](evidence/03-nbns-hostname.png)

## Indicators of compromise
| Type | Value |
|---|---|
| Victim | 10.1.17.215, DESKTOP-L8C5GSJ, shutchenson |
| Fake domain | google-authenticator[.]burleson-appliance[.]net |
| Download server | 5[.]252[.]153[.]241 |
| Second server | 45[.]125[.]66[.]32 |
| File | TeamViewr, SHA-256 <hash> |

## Timeline (from the PCAP)
| Time | Event |
|---|---|
| <time> | DNS query for the fake domain |
| <time> | HTTP GET and download of TeamViewr |
| <time> | First TLS connection to 45[.]125[.]66[.]32 |

## Verdict
<Likely infection via a fake software site, with confidence level.> I confirmed the
download and the follow-on connection. I did not confirm what the file does.

## Recommendations
- Isolate 10.1.17.215 and reset the credentials of shutchenson
- Block the fake domain and both IPs
- Search proxy and DNS logs for other hosts that contacted them
- Collect the file from the host for sandbox analysis

## MITRE ATT&CK
T1204.002 User Execution: Malicious File, T1105 Ingress Tool Transfer. Add T1071.001
only if you confirm C2 over web protocols. Check the IDs against your ATT&CK version.

## What I'd do differently
I now write down the exercise questions first and look up each answer in order. I also
label each finding as confirmed, suspected or hypothesis.
