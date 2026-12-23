# Security and privacy notes

SKOPE performs reconnaissance locally but makes outbound requests to public information services and target websites.

- Obtain authorisation before assessing a target.
- Consider whether external providers may receive target domains or IP addresses through lookups.
- Never commit BuiltWith API keys, credentials, private target lists, or generated reports.
- Treat generated reports as sensitive.
- Validate discovered subdomains, IP ownership, technologies, and exposed services independently.
- Use provider-compliant request rates and respect service terms.
- Do not expose the historical Streamlit implementation as an unrestricted public scanning service.

Report suspected vulnerabilities in this repository privately and do not include sensitive target data in public issues.
