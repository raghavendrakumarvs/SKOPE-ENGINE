# SKOPE — Target Footprinting & Intelligence Engine

SKOPE is a locally run desktop reconnaissance utility for collecting publicly observable domain and infrastructure information. It is a personal / non-commercial project and is not a hosted scanning service. The desktop application runs on the user's computer; selected lookups contact external public services over the internet.

## Desktop baseline

- **Primary source:** `skope-v7.py` (SKOPE v7.0)
- **UI:** Python Tkinter
- **Core functions present in the source:** WHOIS with RDAP fallback, DNS record lookups, passive subdomain collection from external sources, DNS resolution, web-server/header inspection, optional BuiltWith technology lookup, IP/RDAP information, and HTML/CSV output.
- **Optional API key:** BuiltWith key, entered at runtime.

The Windows and Linux executables supplied by the author are separate build artifacts and are not included in this source-only documentation update.

## Network and privacy behaviour

SKOPE is a local desktop program, but it is not fully offline. The current source makes outbound requests to external services including RDAP, crt.sh, HackerTarget, jldc.me, target websites, and (when configured) BuiltWith. Those services may receive the queried domain or IP address. Review the relevant providers' terms and privacy practices before use. Do not enter confidential targets unless the engagement permits disclosure to those services.

## Run from source

Python 3 with Tkinter is required. Install the desktop dependencies:

```bash
python -m pip install -r requirements-desktop.txt
python skope-v7.py
```

See [Usage](docs/USAGE.md) and [Build notes](docs/BUILDING.md).

## Repository contents

- `skope-v7.py` — primary desktop source baseline.
- `skope-web.py` — retained Streamlit/web-era implementation for historical reference; it is not the supported product direction.
- `requirements-desktop.txt` — dependencies for the Tkinter source.
- `requirements-web.txt` — dependencies for the historical Streamlit source.
- `docs/` — usage, build and security notes.

## Project status

This is an exploratory utility, not a validated enterprise reconnaissance platform. Source syntax and repository documentation do not establish that every feature works against every target or operating system. Cross-platform testing, input validation, error handling, UI-thread safety, dependency pinning, and report-quality checks remain future work.

## Licence

No open-source licence is currently granted by this repository. Public visibility on GitHub does not itself grant permission to reuse, modify, or redistribute the code. A licence can be added once the author selects one.
