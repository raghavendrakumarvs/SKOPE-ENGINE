# SKOPE build notes

## Desktop source dependencies

`requirements-desktop.txt` contains third-party Python dependencies for the Tkinter desktop source. Tkinter itself is part of the Python distribution or supplied by the operating system; it is not installed from PyPI.

```bash
python -m pip install -r requirements-desktop.txt
python skope-v7.py
```

## Historical web implementation

`skope-web.py` is retained for reference only. Its dependencies are listed separately in `requirements-web.txt`. It is not the current product direction and should not be deployed as a public scanning service.

## Binary release checklist

Before publishing Windows or Linux executables:
1. Build from a documented commit and clean environment.
2. Record Python, PyInstaller, and dependency versions.
3. Test on a clean supported OS image.
4. Verify launch, DNS/WHOIS lookups, passive-source error handling, and report generation.
5. Scan the artifact and its bundled dependencies.
6. Publish SHA-256 checksums and build metadata with the release.
7. State clearly that outbound lookups contact external providers.

The binaries supplied for comparison have not been run or mapped conclusively to a specific source commit in this update.
