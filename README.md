# SKOPE by 0sn1s.in — Target Footprinting & Intelligence Engine

SKOPE is a personal, non-commercial target-footprinting and intelligence utility. The desktop application runs locally on the user's computer. The updated SKOPE experience is also available through the author's website:

**[Visit 0sn1s.in](https://0sn1s.in)**

## Desktop application

- **Brand:** SKOPE by 0sn1s.in
- **Primary desktop source:** `skope-v7.py` (SKOPE v7.0)
- **Interface:** Python Tkinter
- **Functions:** WHOIS with RDAP fallback, DNS record lookups, passive subdomain discovery from external sources, DNS resolution, web-server/header inspection, optional BuiltWith technology lookup, IP/RDAP information, and HTML/CSV output.
- **Branding:** Master-system SKOPE app mark in the window and header, 0sn1s.in wordmark in the header, plus reusable SVG assets under `assets/branding/`.

## Desktop builds

The author previously tested the supplied Windows and Linux executables. The branding refresh updates the Python source; new branded executable builds still need to be produced and functionally tested on their respective target operating systems before replacing or publishing those binaries.

- Windows target: `SKOPE-Engine.exe`
- Linux target: `SKOPE-Engine-Linux`

Use the [GitHub Releases](https://github.com/raghavendrakumarvs/SKOPE-ENGINE/releases) page for versioned, validated builds when available.

## Run the desktop source

Python 3 with Tkinter is required:

```bash
python -m pip install -r requirements-desktop.txt
python skope-v7.py
```

## Network and privacy behaviour

The desktop application runs locally but is not fully offline. Its current source makes outbound requests to public services including RDAP, crt.sh, HackerTarget, jldc.me, target websites, and (when configured) BuiltWith. Those services may receive queried domain or IP information. Review provider terms and privacy practices before use; do not submit confidential targets unless the engagement permits disclosure to those services.

## Repository contents

- `skope-v7.py` — primary branded desktop source.
- `skope-web.py` — historical Streamlit implementation retained for reference.
- `requirements-desktop.txt` — dependencies for the Tkinter source.
- `requirements-web.txt` — dependencies for the historical Streamlit source.
- `docs/` — usage, build, security and branding notes.

## Project status

The desktop source branding refresh does not constitute a new binary release or formal certification. Validate builds on each target operating system before distribution.

## Licence

No open-source licence is currently granted by this repository. Public visibility on GitHub does not itself grant permission to reuse, modify, or redistribute the code. A licence can be selected separately.
