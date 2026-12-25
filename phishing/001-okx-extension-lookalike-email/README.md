# 001: OKX Extension Lookalike Email

![Verdict](https://img.shields.io/badge/Verdict-Likely%20phishing-red?style=flat-square)
![Confidence](https://img.shields.io/badge/Confidence-Medium--High-orange?style=flat-square)
![Type](https://img.shields.io/badge/Type-Phishing-blue?style=flat-square)

## Summary
An email displayed as "OKX Extension" promoted an OKX Web3 browser extension. The
real sender was a monitoring account on an unrelated Chinese domain, all three email
authentication checks failed or were absent, it was relayed through a VPS hosting
provider, and the extension link contained Unicode lookalike characters. I classify
it as **likely phishing or brand impersonation (medium-high confidence)**. I did not
confirm what the extension does.

## Source
phishing_pot repository, `email/sample-10.eml` (commit: <hash>).
SHA-256 of the file: <hash>. Personal data removed.

## Email details
| Field | Value |
|---|---|
| Display name | OKX Extension |
| Sender address | hpayMonitorPlatform[@]handpay[.]com[.]cn |
| Sent | Wed, 8 Jul 2026, 15:17 +0800 |
| Subject | <subject> |
| Reply-To | <value or none> |
| Attachments | <none or list> |

## Authentication results
| Check | Result | Meaning |
|---|---|---|
| SPF | none (sender IP 180[.]168[.]61[.]82) | handpay.com.cn does not authorize any sending hosts |
| DKIM | fail (no key for signature), signing domain dev[.]roombird[.]ru | the signature belongs to a different domain and cannot be verified |
| DMARC | none, action=none | the domain has no enforcement policy |
| compauth | pass, reason 105 | <explain in your own words after checking Microsoft documentation> |

## Received chain (read bottom to top)
1. <hop closest to the sender: sb8b3bcb5[.]fastvps-server[.]com, 5[.]188[.]28[.]177, a hosting provider>
2. spam1[.]handpay[.]com[.]cn (180[.]168[.]61[.]82)
3. Microsoft servers (these hops are trustworthy)
<Note which hops could be forged and which cannot.>

## Suspicious URL
The Chrome Web Store link contains Unicode lookalike characters in its path
(decoded with Python unicodedata: <code points and the characters they imitate>).
<State what this could achieve, or say you cannot tell.>
Defanged URL: hxxps://<...>

## Evidence
![Email headers](evidence/01-email-header.png)
![Authentication results](evidence/03-authentication-results.png)
![Received chain](evidence/02-received-headers.png)
![Lookalike URL](evidence/04-decoded-email-body.png)

## Indicators of compromise
| Type | Value |
|---|---|
| Sender | hpayMonitorPlatform[@]handpay[.]com[.]cn |
| Domain | handpay[.]com[.]cn, dev[.]roombird[.]ru |
| IP | 5[.]188[.]28[.]177, 180[.]168[.]61[.]82 |
| Host | sb8b3bcb5[.]fastvps-server[.]com |
| URL | hxxps://<...> |

## Additional checks
| Check | Result |
|---|---|
| VirusTotal / urlscan.io on the URL | No security vendor flagged the IP as malicious. |
| AbuseIPDB on 5[.]188[.]28[.]177 | <result and date> |
| Extension ID vs OKX's official listing | No matching search result found. |
| Domain age (WHOIS) | Creation year: 2005 |

## Analysis
<Forged, compromised system, or misused sender? The name hpayMonitorPlatform suggests
an internal monitoring account. Say which explanation the evidence supports.>

## Verdict
Likely malicious OKX brand impersonation – High confidence. The extension ID in the email does not match the verified OKX Wallet extension. An independent extension-tracking source reports that the identified extension was removed from the Chrome Web Store due to malware. VirusTotal did not flag the IP or URL at the time of checking. The actual behaviour of the extension has not been independently examined.

## Recommendations
- Block the sender, the domain and the hosting IP
- Search all mailboxes for the same sender or URL
- Report the extension to Google
- Warn users about unsolicited wallet-extension emails

## MITRE ATT&CK
T1566.002 Phishing: Spearphishing Link

## What I learned
1. I learned how to investigate suspicious emails by analysing email headers, sender details, Received paths, and SPF, DKIM, and DMARC authentication results.
2. I learned to decode Base64 email content, identify Unicode lookalike URLs, investigate browser extension IDs, and check IPs and URLs using threat intelligence tools.
3. I learned to collect IOCs, map findings to MITRE ATT&CK, assess phishing risk with evidence, and document a professional SOC investigation on GitHub.
