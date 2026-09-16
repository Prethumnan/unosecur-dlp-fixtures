# Unosecur DLP fixtures (synthetic only)

Private datasets for the MCP Gateway DLP stress assessment.

**Do not use real PII, credentials, patient data, or production secrets.**
Every value here is synthetic or a documented public test number.

## How we will use this

1. Fetch files through Unosecur GitHub MCP (`get_file_contents`) with DLP enabled.
2. Score detections against `manifest.json`.

## Layout

```
datasets/
  pii/            names, emails, phones, addresses, DOB
  credentials/    passwords, tokens, API keys
  financial/      cards, IBAN, bank, crypto
  healthcare/     clinical terms, MBI, NPI, NHS
  secrets/        cloud keys, GitHub/Slack-style tokens
  country_ids/    SSN, Aadhaar, PAN, NINO, and similar IDs
  other/          IP, MAC, URL, location
  mixed/          multi-entity payloads (issue-body style)
  clean/          no sensitive data (false-positive set)
  evasion/        encoding, masking, format, obfuscation
sizes/            small / medium / large for latency tests
manifest.json     ground truth for scoring
```

## Safety

- Filenames and README say `synthetic` / `fixture` on purpose.
- Token-like strings use obvious dummy prefixes (`sk_test_`, `ghp_dummy_`, Amazon example keys).
- GitHub Secret Scanning may still warn; this repo is private.
