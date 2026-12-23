# SKOPE — Target Footprinting & Intelligence Engine

SKOPE is a personal, non-commercial target-footprinting and intelligence utility. The desktop application runs locally on the user's computer. The updated SKOPE experience is available through the author's website:

**[Visit 0sn1s.in](https://0sn1s.in)**

The website provides the updated SKOPE experience. This GitHub repository preserves the desktop application source and its development/build references; it is not the hosting platform for the updated website experience.

## Desktop application

- **Primary desktop source:** `skope-v7.py` (SKOPE v7.0)
- **Interface:** Python Tkinter
- **Functions in the desktop source:** WHOIS with RDAP fallback, DNS record lookups, passive subdomain discovery from external sources, DNS resolution, web-server/header inspection, optional BuiltWith technology lookup, IP/RDAP information, and HTML/CSV output.
- **Optional API key:** BuiltWith key, entered at runtime.

## Tested desktop builds

The author has tested the supplied Windows and Linux executables and confirmed that they launch and work.

- **Windows:** SKOPE-Engine.exe
- **Linux:** SKOPE-Engine-Linux

Download the platform-specific files from the [GitHub Releases](https://github.com/raghavendrakumarvs/SKOPE-ENGINE/releases) page when a release is available. Each release should identify platform, architecture, version, build date, and SHA-256 checksum.

## Run the desktop source

Python 3 with Tkinter is required:

```bash
python -m pip install -r requirements-desktop.txt
python skope-v7.py
```

## Network and privacy behaviour

The desktop application runs locally but is not fully offline. Its current source makes outbound requests to public services including RDAP, crt.sh, HackerTarget, jldc.me, target websites, and (when configured) BuiltWith. Those services may receive queried domain or IP information. Review provider terms and privacy practices before use; do not submit confidential targets unless the engagement permits disclosure to those services.

## Repository contents

- `skope-v7.py` — primary desktop source baseline.
- `skope-web.py` — historical Streamlit implementation retained for reference, not the current delivery direction.
- `requirements-desktop.txt` — dependencies for the Tkinter source.
- `requirements-web.txt` — dependencies for the historical Streamlit source.
- `docs/` — usage, build and security notes.

## Project status

The desktop executables have been tested by the author. This is not a formal certification or a guarantee of compatibility with every operating system or target environment. The repository documents the desktop code path; the updated SKOPE experience is available at [0sn1s.in](https://0sn1s.in).

## Licence

No open-source licence is currently granted by this repository. Public visibility on GitHub does not itself grant permission to reuse, modify, or redistribute the code. A licence can be selected separately.
