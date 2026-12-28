# 002: OKX Wallet Extension Impersonation Email

![Verdict](https://img.shields.io/badge/Verdict-Likely%20malicious-red?style=flat-square)
![Confidence](https://img.shields.io/badge/Confidence-High%20(extension%20ID)-orange?style=flat-square)
![Type](https://img.shields.io/badge/Type-Phishing-blue?style=flat-square)

## Summary
An email promoting an OKX Web3 Wallet browser extension was sent from an unrelated
Chinese domain through a VPS hosting provider, and it failed email authentication.
Its Chrome Web Store link points to an extension ID that does **not** match the
official OKX Wallet extension. I assess it as **likely malicious extension promotion
and suspected OKX brand impersonation**. I did not analyze the extension itself, so
I cannot say whether it steals data or whether anyone installed it.

## Source
phishing_pot repository, `email/sample-10.eml` (commit: <hash>).
SHA-256 of the file: <hash>. Personal data removed.

## The five questions
1. **Who sent it?** A mismatched sender with failed authentication.
2. **What does it contain?** A Base64-encoded HTML body promoting an extension.
3. **Where does it lead?** A Chrome Web Store page for a non-official extension.
4. **Is it trustworthy?** No. The ID mismatch and a third-party removal record say otherwise.
5. **What should we do?** Block, search mailboxes, check for installs.

## Email details
| Field | Value |
|---|---|
| Display name | OKX Extension |
| From / Return-Path | hpayMonitorPlatform[@]handpay[.]com[.]cn |
| Reply-To | Absent |
| Subject | OKX Web3 Extension on Chrome Web Store |
| Sent | Wed, 8 Jul 2026 15:17 +0800 |
| First external sending server | sb8b3bcb5[.]fastvps-server[.]com (5[.]188[.]28[.]177) |

## Authentication results
| Check | Result | Meaning |
|---|---|---|
| SPF | None | handpay[.]com[.]cn does not authorize any sending hosts |
| DKIM | Fail | The signature belongs to dev[.]roombird[.]ru and cannot be verified |
| DMARC | None | The domain publishes no enforcement policy |
| compauth | Pass, reason 105 | <explain in your own words after checking Microsoft documentation> |

Missing or failed authentication is suspicious but does not prove phishing on its own.

## Email body
The HTML part was Base64-encoded. I decoded it with Python's `email` parser and found
text promoting OKX Web3 Wallet, browser-based wallet features, Web3 apps and multiple
blockchains. <Note whether the link text (anchor text) matches the real destination (href).>

## Link and extension ID comparison
The link goes to `chromewebstore[.]google[.]com`, a legitimate domain, but a legitimate
host does not make every extension on it legitimate.

| Source | Extension ID |
|---|---|
| Link in the email | inophbikolocpigmkhllfkdkiccjpggh |
| Official OKX Wallet listing (source: <where you got it>) | mcohilncbfahbmgdjkbpemcciiolgcge |

**The IDs are different.** This is the strongest finding.

## Redirect check
`curl -I` returned `HTTP/2 200` with no redirect. A 200 only means the page loaded. It
does not mean the extension is safe.

## Extension analysis
Metadata from an archived Chrome-Stats record (third-party source):

| Permission | Purpose | Malicious by itself? |
|---|---|---|
| Alarms | Schedule background tasks | No |
| Storage | Store data in the browser | No |

| Host permission | Likely purpose |
|---|---|
| api[.]coingecko[.]com | Crypto prices |
| ethereum[.]publicnode[.]com, base-rpc[.]publicnode[.]com, arbitrum-one-rpc[.]publicnode[.]com, api[.]mainnet-beta[.]solana[.]com | Blockchain access |
| metaportfolio[.]services | Purpose not established |

VirusTotal reported 0 detections for metaportfolio[.]services (checked <date>). That
means no vendor flagged it in that scan, not that it is safe. An archived third-party
record also states that the extension was removed from the Chrome Web Store for malware.
I did not verify that independently.

## Indicators of compromise
| Type | Value |
|---|---|
| Sender | hpayMonitorPlatform[@]handpay[.]com[.]cn |
| Sender domain | handpay[.]com[.]cn |
| DKIM signing domain | dev[.]roombird[.]ru |
| Sending IP / host | 5[.]188[.]28[.]177, sb8b3bcb5[.]fastvps-server[.]com |
| Extension ID | inophbikolocpigmkhllfkdkiccjpggh |
| External domain | metaportfolio[.]services |

## Evidence
![Headers](evidence/01-email-headers.png)
![Authentication results](evidence/02-authentication-results.png)
![Extension ID comparison](evidence/03-extension-id-comparison.png)
![Extension permissions](evidence/04-extension-permissions.png)

## Verdict
**Likely malicious extension promotion, suspected OKX impersonation.**
- High confidence: the advertised extension ID is not the official OKX Wallet ID.
- Moderate to high: the email is malicious, given the failed authentication and brand
  impersonation indicators.
- Not established: what the extension does, and whether any recipient installed it.

## Recommended response
1. Search all mailboxes for the same sender, subject and link.
2. Check whether anyone clicked or installed the extension.
3. Identify affected users and computers.
4. Quarantine the email, block the sender and domain, and block the extension ID where possible.
5. Investigate any affected machine if the extension was installed.

## Limitations
I did not run the extension and relied on a third-party archive for its metadata. The
removal-for-malware claim is unverified.

## MITRE ATT&CK
T1566.002 Phishing: Spearphishing Link. T1176 Browser Extensions applies only if a
malicious extension is installed, which was not established. Check the IDs against your
ATT&CK version.

## What I learned
<one or two sentences in your own words>
