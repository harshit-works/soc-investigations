# 002: NetSupport RAT Command-and-Control Traffic (Zeek and Wireshark)

![Type](https://img.shields.io/badge/Type-Network%20threat%20hunt-blue?style=flat-square)
![Verdict](https://img.shields.io/badge/Verdict-Likely%20malicious-red?style=flat-square)
![Confidence](https://img.shields.io/badge/Confidence-High%20(traffic%20pattern)-orange?style=flat-square)

## Summary
In a packet capture from Malware-Traffic-Analysis.net, the internal host 10.2.28.88
repeatedly sent HTTP POST requests to the bare IP 45[.]131[.]214[.]85 for `/fakeurl.htm`,
using the User-Agent `NetSupport Manager/1.3`. The server identified itself as
`NetSupport Gateway/1.92`. The body pattern (`CMD=POLL`, then `CMD=ENCD` with encoded
`DATA`) matches publicly documented NetSupport RAT command-and-control traffic.

NetSupport Manager is legitimate remote-administration software, so network evidence alone
cannot prove that this deployment is unauthorized. I assess the activity as **likely
NetSupport RAT C2 (high confidence on the traffic pattern, not confirmed on the endpoint)**
and recommend treating the host as compromised until shown otherwise.

## Source and scope
PCAP: `2026-02-28-traffic-analysis-exercise.pcap` from malware-traffic-analysis.net.
Tools: Zeek, Wireshark. Read-only analysis. The PCAP is not included in this repo.

## Method
1. Ranked internal hosts by connection count in `conn.log`. 10.2.28.88 was the host of interest.
2. Profiled its services (DNS, LDAP, Kerberos, SMB, RPC), which indicates a Windows
   Active Directory environment.
3. Reviewed DNS. Microsoft lookups were normal. Failed lookups for `wpad.easyas123[.]tech`
   (NXDOMAIN) are not malicious on their own.
4. Reviewed `http.log`: repeated POSTs to a raw IP with an unusual User-Agent.
5. Followed the TCP stream in Wireshark to read the payload.
6. Checked `ssl.log`. There was no TLS record for that IP, so the traffic was cleartext HTTP.

## Key findings
| Finding | Evidence |
|---|---|
| Host of interest | 10.2.28.88 |
| Destination | 45[.]131[.]214[.]85, a raw IP with no hostname |
| Requests | Repeated HTTP POSTs to `/fakeurl.htm` |
| User-Agent | NetSupport Manager/1.3 |
| Server header | NetSupport Gateway/1.92 (Windows NT) |
| Request body | `CMD=POLL INFO=1 ACK=1` |
| Server reply | HTTP 200 with `CMD=ENCD ES=1 DATA=<encoded>` |
| Pattern | Requests repeat at what looked like regular intervals (not yet measured) |
| Transport | Cleartext HTTP. No matching TLS record. |

## Why this is more than suspicious
- Public research documents the same URI, User-Agent and body fields as NetSupport RAT C2.
- The destination is a raw IP running a gateway service, not a normal website.
- Requests repeat on a schedule, and the replies carry encoded data.
- The same host otherwise shows only normal Windows and Microsoft traffic.

## Not yet checked
These would strengthen the conclusion and are next steps:
- The polling interval, measured from packet timestamps.
- The destination port, duration and bytes from `conn.log`.
- The victim's hostname, username and MAC address.
- The reputation of 45[.]131[.]214[.]85.
- Zeek recorded many 36-byte request bodies, while the first POST I inspected had
  `Content-Length: 22`. I did not compare the message types.

## Evidence

![Host identification](evidence/01-host-identification.png)
*Connections per internal host. 10.2.28.88 is the host of interest.*

![Destination analysis](evidence/02-destination-analysis.png)
*Destinations contacted by 10.2.28.88.*

![Service and port analysis](evidence/03-service-port-analysis.png)
*Services used by the host: DNS, LDAP, Kerberos, SMB and RPC.*

![DNS investigation](evidence/04-dns-investigation.png)
*DNS queries, including the failed WPAD lookups.*

![HTTP investigation](evidence/05-http-investigation.png)
*Repeated POST requests to /fakeurl.htm on the external IP.*

![HTTP payload analysis](evidence/06-http-payload-analysis.png)
*TCP stream showing CMD=POLL and the server's CMD=ENCD reply.*

![TLS analysis](evidence/07-tls-analysis.png)
*No TLS record for the suspicious IP, so the traffic was cleartext HTTP.*


## Indicators of compromise
| Type | Value |
|---|---|
| Internal host | 10.2.28.88 |
| C2 IP | 45[.]131[.]214[.]85 |
| URL | hxxp://45[.]131[.]214[.]85/fakeurl[.]htm |
| User-Agent | NetSupport Manager/1.3 |
| Server header | NetSupport Gateway/1.92 (Windows NT) |
| Body strings | CMD=POLL, CMD=ENCD, ES=1 |

## Detection opportunities
- **Network (Suricata or Zeek):** an HTTP POST for `/fakeurl.htm`, or a `NetSupport`
  User-Agent, going to an external IP. I plan to write this as a Suricata rule in my lab.
- **Endpoint (Sysmon and Wazuh):** `client32.exe` launched from `ProgramData` or `AppData`,
  and the NetSupport client connecting to a raw IP.

## Recommended response
1. Isolate 10.2.28.88 and check whether NetSupport is authorized on it.
2. Identify the process making the connections and the user who installed it.
3. Block 45[.]131[.]214[.]85 and search proxy and DNS logs for other hosts contacting it.
4. Review the host for persistence and for how the client arrived.
5. Reset the credentials of the affected user.

## MITRE ATT&CK
T1219 Remote Access Software, T1071.001 Web Protocols. Initial access is unknown.

## Limitations
This is network evidence only. I had no endpoint logs and did not see the installation, so
I cannot say how the client arrived, what the operator did, or whether data left the network.

## What I'd do differently
I now write down the investigation questions first, identify the victim (host, user, MAC)
early, and measure the polling interval instead of describing it as regular.
