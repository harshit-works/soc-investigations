# SOC Toolkit – Python IOC Extractor

## Overview
A beginner-friendly Python cybersecurity project that extracts Indicators of Compromise (IOCs) from text files using Regular Expressions.

## Features
Currently extracts:
- IPv4 addresses
- Domains
- URLs
- MD5 hashes
- SHA1 hashes
- SHA256 hashes

## Technologies
- Python 3
- Regular Expressions (`re` module)

## How to Run
1. Clone or download this repository.
2. Place the input text file in the project folder.
3. Run:

```bash
python ioc_extractor.py
```

## Current Limitations
- Regex patterns need further refinement.
- IP address validation is basic.
- Domain extraction has limited character support.
- URL and hash validation can be improved.

## Future Improvements
- Improve IOC extraction accuracy.
- Add email address extraction.
- Remove duplicate IOCs.
- Export results into a structured report.

## Disclaimer
This project is for educational and defensive cybersecurity learning purposes. Sample indicators are fictional training data.
