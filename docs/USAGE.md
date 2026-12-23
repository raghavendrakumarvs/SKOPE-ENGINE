# SKOPE usage notes

## Scope and authorisation

Use SKOPE only for domains and infrastructure that you own or are explicitly authorised to assess. Passive third-party data sources can still receive the target domain as a query. Confirm that using those sources is permitted by the engagement.

## Running the desktop source

```bash
python -m pip install -r requirements-desktop.txt
python skope-v7.py
```

Enter a domain name and, if applicable, a BuiltWith API key. The key is entered at runtime and is not intended to be committed to the repository.

## Data-source expectations

The current source uses a mixture of:
- Local DNS and socket operations.
- WHOIS / RDAP lookups.
- Certificate-transparency and public subdomain lookup services.
- HTTP requests to the target website.
- An optional BuiltWith API lookup.

Results depend on provider availability, rate limits, DNS visibility, network reachability, and target configuration. Missing data is not proof that an asset or record does not exist.

## Output handling

HTML and CSV reports may contain domain, infrastructure, and contact information. Review them before sharing and store them as engagement-sensitive data where appropriate.
