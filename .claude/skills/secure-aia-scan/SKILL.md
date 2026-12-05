---
name: secure-aia-scan
description: Security and best-practice checklist for the HOPE SPACE project. Use before every commit.
---

Run `python tools/scan.py`. It checks:

- every `.scm` is valid JSON and every `.bky` is well-formed XML
- every component named in a `.bky` exists in the matching `.scm`
- every `Uuid` is unique
- every screen opened by a block exists
- no real-looking phone numbers, emails, API keys or tokens
- no `http://` links and no external URLs that were not requested
- no cloud or web components that would send journal data off the device
- required notices are present on Find Support, Journal and Sharing Board

Then read the report by hand. A clean script does not replace judgement. Anything the script can't see, such as artwork copyright, goes in your report as unverified.
