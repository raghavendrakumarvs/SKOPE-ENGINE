#!/usr/bin/env python3
import socket
import whois
import dns.resolver
import requests
import json
import re
import csv
import concurrent.futures
import threading
import os
import sys
import webbrowser
from datetime import datetime
import tkinter as tk
import ctypes

APP_ICON_PNG = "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"

def _load_private_inter_font():
    """Load the bundled Inter variable font privately for this process on Windows."""
    if os.name != "nt":
        return False
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    font_path = os.path.join(base_dir, "assets", "fonts", "Inter.ttf")
    if not os.path.isfile(font_path):
        return False
    try:
        # FR_PRIVATE keeps the font available to this app without installing it system-wide.
        return bool(ctypes.windll.gdi32.AddFontResourceExW(font_path, 0x10, 0))
    except Exception:
        return False


UI_FONT = "Inter" if _load_private_inter_font() else "Segoe UI"


def _make_master_brand_icon(root):
    image = tk.PhotoImage(data=APP_ICON_PNG)
    root.iconphoto(True, image)
    return image

def _add_master_wordmark(parent):
    frame=tk.Frame(parent,bg="#1e293b")
    frame.grid(row=0,column=2,sticky="e",padx=(8,16))
    for part,color in (("0sn","#F5F7FA"),("1","#00E5FF"),("s.in","#F5F7FA")):
        tk.Label(frame,text=part,bg="#1e293b",fg=color,font=(UI_FONT,13,"bold")).pack(side="left")
    return frame


from tkinter import ttk, messagebox, scrolledtext

# Global Data Model
recon_data = {
    "target": "",
    "timestamp": "",
    "whois": {},
    "dns": {},
    "subdomains": [],
    "webserver": {},
    "network": {},
    "ports": [],
    "location": {},
    "contacts": {"emails": [], "phones": [], "faxes": []}
}

COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 111: "RPCBind", 135: "RPC", 139: "NetBIOS",
    443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S", 1433: "MSSQL",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 8080: "HTTP-Proxy", 8443: "HTTPS-Proxy"
}

class SkopeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("SKOPE by 0sn1s.in | v7.0 - Target Intelligence Engine")
        self.root.geometry("950x720")
        self.root.configure(bg="#0f172a")
        self.app_icon = _make_master_brand_icon(self.root)
        self._build_brand_menu()
        
        # Base font scale factor tracker
        self.current_font_size = 11

        # Apply modern dark styling configurations
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure(".", background="#0f172a", foreground="#e2e8f0")
        self.style.configure("TProgressbar", thickness=15, troughcolor="#1e293b", background="#38bdf8")
        
        self.style.configure("Header.TFrame", background="#1e293b")
        self.style.configure("Control.TFrame", background="#0f172a")
        self.style.configure("Footer.TFrame", background="#1e293b")

        self.build_ui()
        self.apply_font_scale()
        
    def _build_brand_menu(self):
        menu_bar = tk.Menu(self.root)
        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About SKOPE", command=self.show_about)
        help_menu.add_command(label="Visit 0sn1s.in", command=lambda: webbrowser.open("https://0sn1s.in"))
        menu_bar.add_cascade(label="Help", menu=help_menu)
        self.root.config(menu=menu_bar)

    def show_about(self):
        messagebox.showinfo("About SKOPE", "SKOPE by 0sn1s.in\\nVersion 7.0 — Desktop Edition\\n\\nTarget Footprinting & Intelligence Engine\\nWebsite: https://0sn1s.in")

    def build_ui(self):
        # Header Panel
        self.header_frame = ttk.Frame(self.root, style="Header.TFrame", padding=10)
        self.header_frame.pack(fill="x", side="top")
        tk.Label(self.header_frame,image=self.app_icon,bg="#1e293b").grid(row=0,column=0,rowspan=2,padx=(2,12))
        
        self.title_label = tk.Label(self.header_frame, text="SKOPE // TARGET FOOTPRINTING ENGINE", bg="#1e293b", fg="#38bdf8", font=("Courier", 18, "bold"))
        self.title_label.grid(row=0, column=1, sticky="w")
        
        self.author_label = tk.Label(self.header_frame, text="by 0sn1s.in  |  Target Footprinting & Intelligence", bg="#1e293b", fg="#94a3b8", font=("Segoe UI", 9, "italic"))
        self.author_label.grid(row=1, column=1, sticky="w")

        # 0sn1s.in master wordmark
        _add_master_wordmark(self.header_frame)
        # Font Sizing / Zoom Controller Layout
        zoom_frame = tk.Frame(self.header_frame, bg="#1e293b")
        zoom_frame.grid(row=0, column=3, rowspan=2, sticky="e", padx=8)
        
        zoom_lbl = tk.Label(zoom_frame, text="FONT SIZE ZOOM:", bg="#1e293b", fg="#e2e8f0", font=("Segoe UI", 8, "bold"))
        zoom_lbl.pack(side="left", padx=5)
        
        zoom_out_btn = tk.Button(zoom_frame, text=" A- ", bg="#334155", fg="#e2e8f0", font=("Segoe UI", 9, "bold"), bd=0, padx=5, command=self.zoom_out)
        zoom_out_btn.pack(side="left", padx=2)
        
        zoom_in_btn = tk.Button(zoom_frame, text=" A+ ", bg="#38bdf8", fg="#0f172a", font=("Segoe UI", 9, "bold"), bd=0, padx=5, command=self.zoom_in)
        zoom_in_btn.pack(side="left", padx=2)
        
        self.header_frame.columnconfigure(1, weight=1)

        # Control Panel Wrapper
        self.control_frame = ttk.Frame(self.root, style="Control.TFrame", padding=15)
        self.control_frame.pack(fill="x")

        self.lbl_target = ttk.Label(self.control_frame, text="Target Domain:")
        self.lbl_target.grid(row=0, column=0, sticky="w", padx=5, pady=5)
        
        # Text input configuration with contrasting dark font against a crisp white field background
        self.domain_entry = tk.Entry(self.control_frame, bg="#ffffff", fg="#0f172a", insertbackground="#0f172a", bd=1, relief="solid")
        self.domain_entry.insert(0, "example.com")
        self.domain_entry.grid(row=0, column=1, sticky="w", padx=5, pady=5)

        self.lbl_key = ttk.Label(self.control_frame, text="BuiltWith Key (Optional):")
        self.lbl_key.grid(row=0, column=2, sticky="w", padx=15, pady=5)
        
        self.key_entry = tk.Entry(self.control_frame, bg="#fef08a", fg="#0f172a", insertbackground="#0f172a", bd=1, relief="solid", show="*")
        self.key_entry.grid(row=0, column=3, sticky="w", padx=5, pady=5)

        self.scan_btn = tk.Button(self.control_frame, text="LAUNCH RECON", bg="#38bdf8", fg="#0f172a", activebackground="#0ea5e9", bd=0, command=self.start_scan_thread)
        self.scan_btn.grid(row=0, column=4, padx=20, pady=5)

        # Progress Indicator Frame
        self.progress = ttk.Progressbar(self.root, orient="horizontal", mode="determinate")
        self.progress.pack(fill="x", padx=15, pady=5)

        # Scrolling Monitor Output View
        self.terminal = scrolledtext.ScrolledText(self.root, bg="#020617", fg="#10b981", insertbackground="white", font=("Courier", 11), bd=0, highlightthickness=1, highlightbackground="#334155")
        self.terminal.pack(fill="both", expand=True, padx=15, pady=10)
        self.log("[+] System initialized. Ready to footprint target infrastructure.\n")

        # Action Button Footer Dock Frame
        self.footer_frame = ttk.Frame(self.root, style="Footer.TFrame", padding=10)
        self.footer_frame.pack(fill="x", side="bottom")
        self.footer_frame.pack_forget() # Kept hidden dynamically until a dataset exists in memory

        self.view_html_btn = tk.Button(self.footer_frame, text="Open HTML Dashboard", bg="#1e293b", fg="#38bdf8", activebackground="#334155", bd=1, relief="solid", command=self.open_html)
        self.view_html_btn.pack(side="left", padx=10)

        self.open_csv_btn = tk.Button(self.footer_frame, text="Open Subdomains CSV", bg="#1e293b", fg="#38bdf8", activebackground="#334155", bd=1, relief="solid", command=self.open_csv)
        self.open_csv_btn.pack(side="left", padx=10)

    def apply_font_scale(self):
        base_sz = self.current_font_size
        self.style.configure("TLabel", font=("Segoe UI", base_sz, "bold"))
        self.title_label.configure(font=("Courier", int(base_sz * 1.6), "bold"))
        self.author_label.configure(font=("Segoe UI", int(base_sz * 0.8), "italic"))
        self.lbl_target.configure(font=("Segoe UI", base_sz, "bold"))
        self.lbl_key.configure(font=("Segoe UI", base_sz, "bold"))
        self.domain_entry.configure(font=("Segoe UI", base_sz))
        self.key_entry.configure(font=("Segoe UI", base_sz))
        self.scan_btn.configure(font=("Segoe UI", base_sz, "bold"))
        self.terminal.configure(font=("Courier", base_sz))
        self.view_html_btn.configure(font=("Segoe UI", base_sz, "bold"))
        self.open_csv_btn.configure(font=("Segoe UI", base_sz, "bold"))
        
    def zoom_in(self):
        if self.current_font_size < 28:
            self.current_font_size += 2
            self.apply_font_scale()

    def zoom_out(self):
        if self.current_font_size > 8:
            self.current_font_size -= 2
            self.apply_font_scale()
        
    def log(self, text):
        self.terminal.insert(tk.END, text + "\n")
        self.terminal.see(tk.END)

    def update_progress(self, val):
        self.progress['value'] = val
        self.root.update_idletasks()

    def start_scan_thread(self):
        target = self.domain_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Please provide a valid target domain configuration.")
            return
        
        target = re.sub(r'(https?://)?(www\.)?', '', target).split('/')[0]
        bw_key = self.key_entry.get().strip() or None

        self.scan_btn.config(state="disabled")
        self.footer_frame.pack_forget()
        self.terminal.delete("1.0", tk.END)
        self.progress['value'] = 0
        
        threading.Thread(target=self.run_engine, args=(target, bw_key), daemon=True).start()

    def run_engine(self, domain, bw_key):
        global recon_data
        
        # Flush old state metrics cleanly to guarantee data accuracy between sequential runs
        recon_data = {
            "target": domain,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "whois": {},
            "dns": {},
            "subdomains": [],
            "webserver": {},
            "network": {},
            "ports": [],
            "location": {},
            "contacts": {"emails": [], "phones": [], "faxes": []}
        }

        # Dynamic output filenames matching requested convention profiles
        self.html_out = f"skope_{domain}.html"
        self.csv_out = f"skope_{domain}_subdomains.csv"

        # Step 1: WHOIS Registry Mapping
        self.log(f"[*] Task 1/6: Querying Registry WHOIS for {domain}...")
        try:
            w = whois.whois(domain)
            recon_data["whois"] = {
                "Registrar": w.registrar, "Creation Date": str(w.creation_date),
                "Expiration Date": str(w.expiration_date),
                "Name Servers": ", ".join(w.name_servers) if isinstance(w.name_servers, list) else w.name_servers,
                "Emails": ", ".join(w.emails) if isinstance(w.emails, list) else w.emails
            }
            self.log("[+] WHOIS records scraped over Port 43.")
        except Exception:
            self.log("[!] Port 43 blocked. Testing web RDAP backup pipelines...")
            try:
                res = requests.get(f"https://rdap.org/domain/{domain}", timeout=5).json()
                recon_data["whois"] = {
                    "Registrar": "Parsed via RDAP", "Creation Date": "N/A", "Expiration Date": "N/A",
                    "Name Servers": ", ".join([ns.get("ldhName", "") for ns in res.get("nameservers", [])]),
                    "Emails": "Protected/Masked"
                }
                self.log("[+] Fallback WHOIS data mapped successfully.")
            except Exception:
                recon_data["whois"] = {"Error": "All registration record requests timed out."}
        self.update_progress(15)

        # Step 2: Zone Records Check
        self.log(f"\n[*] Task 2/6: Resolving core DNS zone configurations...")
        for r_type in ['A', 'AAAA', 'MX', 'NS', 'TXT']:
            try:
                answers = dns.resolver.resolve(domain, r_type)
                recon_data["dns"][r_type] = [str(rdata) for rdata in answers]
                self.log(f"  - Discovered {len(recon_data['dns'][r_type])} native {r_type} structural mapping rows.")
            except Exception: 
                continue
        self.update_progress(30)

        # Step 3: Deep Subdomain Aggregation
        self.log(f"\n[*] Task 3/6: Spawning multi-source passive subdomain harvest modules...")
        raw_subs = set()
        try:
            res = requests.get(f"https://crt.sh/?q=%.{domain}&output=json", timeout=6)
            if res.status_code == 200:
                for item in res.json():
                    p = item['name_value'].lower().replace("*.", "").strip()
                    if domain in p: raw_subs.add(p)
        except Exception: pass
        try:
            res = requests.get(f"https://jldc.me/anubis/subdomains/{domain}", timeout=5)
            if res.status_code == 200:
                for s in res.json(): 
                    if domain in s: raw_subs.add(s.strip().lower())
        except Exception: pass
        try:
            backup_res = requests.get(f"https://api.hackertarget.com/hostsearch/?q={domain}", timeout=5)
            if backup_res.status_code == 200 and "error" not in backup_res.text:
                for line in backup_res.text.split("\n"):
                    if "," in line:
                        sub = line.split(",")[0].lower().strip()
                        if domain in sub: raw_subs.add(sub)
        except Exception: pass

        if raw_subs:
            self.log(f"[+] Total passive structures harvested: {len(raw_subs)} unique references.")
            self.log("[*] Engaging thread matrix to verify live operational status...")
            resolved = []
            def check_sub(sub):
                try:
                    return {"subdomain": sub, "ip": socket.gethostbyname(sub)}
                except socket.gaierror: return None
            with concurrent.futures.ThreadPoolExecutor(max_workers=35) as executor:
                results = executor.map(check_sub, sorted(list(raw_subs)))
                for r in results:
                    if r: resolved.append(r)
            recon_data["subdomains"] = resolved
            self.log(f"[+] Operational asset discovery mapped: {len(resolved)} hosts responded active.")
        else:
            self.log("[-] Subdomain analysis modules returned clean matrices.")
        self.update_progress(60)

        # Step 4: Web Application Footprint & Scraping
        self.log(f"\n[*] Task 4/6: Analysing HTTP structural elements & scraping contact layers...")
        frameworks = []
        sb, os_guess = "Hidden", "Unknown"
        if bw_key:
            try:
                res = requests.get(f"https://api.builtwith.com/v22/api.json?KEY={bw_key}&LOOKUP={domain}", timeout=5).json()
                for path in res.get("Paths", []):
                    for tech in path.get("Technologies", []):
                        if any(c in ["framework", "cms", "javascript"] for c in tech.get("Categories", [])):
                            frameworks.append(tech.get("Name"))
                frameworks = list(set(frameworks))[:6]
            except Exception: pass
        try:
            h = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0"}
            res = requests.get(f"https://{domain}", headers=h, timeout=5, allow_redirects=True)
            sb = res.headers.get('Server', 'Hidden')
            html = res.text
            if any(x in sb.lower() for x in ['ubuntu', 'debian', 'linux']): os_guess = "Likely Linux"
            elif 'iis' in sb.lower(): os_guess = "Windows Server"
            
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,4}', html)
            valid_e = [e for e in set(emails) if not e.endswith(('.png', '.jpg', '.w3.org'))]
            
            phones = set()
            num_pattern = r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
            for line in html.split('\n'):
                if any(k in line.lower() for k in ["phone", "tel:", "contact"]):
                    for m in re.findall(num_pattern, line): phones.add(m)
            
            recon_data["contacts"] = {"emails": list(valid_e)[:5], "phones": list(phones)[:5], "faxes": []}
            self.log(f"[+] Harvested {len(valid_e)} active emails and {len(phones)} telephone markers via OSINT regex.")
        except Exception: pass
        recon_data["webserver"] = {"Server Banner": sb, "Tech Stack Frameworks": ", ".join(frameworks) if frameworks else "Hidden", "Inferred Operating System": os_guess}
        self.update_progress(75)

        # Step 5: Primary Infrastructure Review (FIXED: Integrated Socket Banner Grabbing here)
        self.log(f"\n[*] Task 5/6: Resolving primary data core mapping and scanning services...")
        try:
            ip = socket.gethostbyname(domain)
            recon_data["network"]["IP"] = ip
            
            ip_url = f"https://rdap.arin.net/registry/ip/{ip}"
            res = requests.get(ip_url, timeout=4)
            if res.status_code == 200:
                recon_data["network"]["ISP/Owner"] = res.json().get('name', 'Unknown')
            else:
                recon_data["network"]["ISP/Owner"] = "Cloud/Hosting Provider"

            open_p = []
            def cp(port):
                try:
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                        s.settimeout(2.0)
                        if s.connect_ex((ip, port)) == 0:
                            banner = ""
                            try:
                                if port in [80, 8080]:
                                    s.sendall(b"HEAD / HTTP/1.1\r\nHost: " + domain.encode() + b"\r\n\r\n")
                                elif port in [443, 8443]:
                                    return port, f"{COMMON_PORTS[port]} (SSL/TLS Service)"
                                
                                ready_data = s.recv(1024).decode('utf-8', errors='ignore').strip()
                                if ready_data:
                                    server_match = re.search(r'Server:\s*(.*)', ready_data, re.IGNORECASE)
                                    if server_match:
                                        banner = server_match.group(1).strip()
                                    else:
                                        banner = ready_data.split('\n')[0].strip()
                            except Exception: pass
                            
                            service_desc = f"{COMMON_PORTS[port]} [{banner}]" if banner else COMMON_PORTS[port]
                            return port, service_desc
                except Exception: pass
                return None

            with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
                res = ex.map(cp, COMMON_PORTS.keys())
                for r in res:
                    if r:
                        open_p.append({"port": r[0], "service": r[1], "status": "Open"})
                        self.log(f"  [!] Found Active Service: Port {r[0]} - {r[1]} is exposed open.")
            recon_data["ports"] = open_p
        except Exception: ip = None
        self.update_progress(90)

        # Step 6: Location Lookups
        self.log(f"\n[*] Task 6/6: Tracking physical server geolocation coordinate indexes...")
        if ip:
            try:
                res = requests.get(f"http://ip-api.com/json/{ip}", timeout=4).json()
                if res.get('status') == 'success':
                    recon_data["location"] = {"Country": res.get('country'), "City": res.get('city'), "Coordinates": f"{res.get('lat')}, {res.get('lon')}"}
            except Exception:
                try:
                    res = requests.get(f"https://freeipapi.com/api/json/{ip}", timeout=4).json()
                    recon_data["location"] = {"Country": res.get('countryName'), "City": res.get('cityName'), "Coordinates": f"{res.get('latitude')}, {res.get('longitude')}"}
                except Exception:
                    recon_data["location"] = {"Country": "Unknown", "City": "Throttled", "Coordinates": "N/A"}
        self.update_progress(95)

        # File Compilation Outputs
        self.log(f"\n[*] Compiling intelligence payload output formats...")
        self.export_payloads()
        self.update_progress(100)
        
        self.log("\n[++] SKOPE processing sequence successfully concluded. View outputs below.")
        self.scan_btn.config(state="normal")
        self.footer_frame.pack(fill="x", side="bottom")

    def export_payloads(self):
        with open(self.csv_out, mode='w', newline='') as f:
            w = csv.writer(f)
            w.writerow(["Subdomain", "IP Address"])
            for entry in recon_data["subdomains"]:
                w.writerow([entry["subdomain"], entry["ip"]])
                
        emails_html = "".join([f"<li>{e}</li>" for e in recon_data["contacts"]["emails"]]) if recon_data["contacts"]["emails"] else "<li>No exposed business emails found</li>"
        phones_html = "".join([f"<li>{p}</li>" for p in recon_data["contacts"]["phones"]]) if recon_data["contacts"]["phones"] else "<li>No standard telephone tags visible</li>"
        
        dns_rows_html = ""
        if recon_data["dns"]:
            for rtype, records in recon_data["dns"].items():
                rec_list = "".join([f"<li>{r}</li>" for r in records])
                dns_rows_html += f"<tr><th>{rtype} Zone Block</th><td><ul>{rec_list}</ul></td></tr>"
        else:
            dns_rows_html = "<tr><td colspan='2'>No active records cataloged.</td></tr>"

        html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8"><title>SKOPE Target Intelligence - {recon_data['target']}</title>
            <style>
                body {{ font-family: 'Segoe UI', sans-serif; background-color: #0f172a; color: #e2e8f0; margin: 0; padding: 20px; }}
                .container {{ max-width: 1100px; margin: auto; }}
                h1 {{ color: #38bdf8; border-bottom: 2px solid #1e293b; padding-bottom: 10px; }}
                .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(450px, 1fr)); gap: 20px; }}
                .card {{ background-color: #1e293b; border-radius: 8px; padding: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
                h3 {{ color: #f43f5e; margin-top: 0; border-bottom: 1px solid #334155; padding-bottom: 5px; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
                th, td {{ text-align: left; padding: 8px; border-bottom: 1px solid #334155; }}
                th {{ color: #38bdf8; font-size: 0.9em; }}
                ul {{ padding-left: 20px; margin: 5px 0; }}
                li {{ font-family: monospace; color: #cbd5e1; font-size: 0.9em; }}
                .badge {{ background-color: #10b981; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.8em; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>SKOPE by 0sn1s.in — Intelligence Dashboard</h1>
                <p><strong>Target:</strong> {recon_data['target']} | <strong>Executed:</strong> {recon_data['timestamp']}</p>
                <div class="grid">
                    <div class="card">
                        <h3>Infrastructure & Geolocation</h3>
                        <table>
                            <tr><th>IP Address</th><td>{recon_data['network'].get('IP', 'N/A')}</td></tr>
                            <tr><th>ISP Ownership</th><td>{recon_data['network'].get('ISP/Owner', 'N/A')}</td></tr>
                            <tr><th>Location</th><td>{recon_data['location'].get('City', 'N/A')}, {recon_data['location'].get('Country', 'N/A')} ({recon_data['location'].get('Coordinates', 'N/A')})</td></tr>
                        </table>
                    </div>
                    <div class="card">
                        <h3>Scraped Contacts (OSINT)</h3>
                        <table>
                            <tr><th>Emails</th><td><ul>{emails_html}</ul></td></tr>
                            <tr><th>Phones</th><td><ul>{phones_html}</ul></td></tr>
                        </table>
                    </div>
                    <div class="card">
                        <h3>Web Technology</h3>
                        <table>
                            <tr><th>Server Banner</th><td>{recon_data['webserver'].get('Server Banner', 'N/A')}</td></tr>
                            <tr><th>Frameworks</th><td>{recon_data['webserver'].get('Tech Stack Frameworks', 'N/A')}</td></tr>
                            <tr><th>Inferred OS</th><td>{recon_data['webserver'].get('Inferred Operating System', 'N/A')}</td></tr>
                        </table>
                    </div>
                    <div class="card">
                        <h3>Exposed Ports & Services</h3>
                        {"<table><tr><th>Port</th><th>Service Banner Info</th></tr>" if recon_data['ports'] else "<p>No common administrative infrastructure exposed open.</p>"}
                        {"".join([f"<tr><td><strong>{p['port']}</strong></td><td>{p['service']} <span class='badge'>Open</span></td></tr>" for p in recon_data['ports']]) if recon_data['ports'] else ""}
                        {"</table>" if recon_data['ports'] else ""}
                    </div>
                    <div class="card" style="grid-column: span 2;">
                        <h3>DNS Zone Records</h3>
                        <table>
                            {dns_rows_html}
                        </table>
                    </div>
                    <div class="card" style="grid-column: span 2;">
                        <h3>Active Subdomains Found ({len(recon_data['subdomains'])})</h3>
                        <div style="max-height: 300px; overflow-y: auto; background: #0f172a; padding: 15px; border-radius: 6px; border: 1px solid #334155;">
                            <ul style="display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 10px; list-style-type: none; padding-left: 0;">
                                {"".join([f"<li style='background:#1e293b; padding:6px; border-radius:4px; border-left:3px solid #38bdf8;'><strong>{entry['subdomain']}</strong><br><span style='color:#94a3b8; font-size:0.9em;'>{entry['ip']}</span></li>" for entry in recon_data['subdomains']]) if recon_data['subdomains'] else "<li>No subdomains mapped</li>"}
                            </ul>
                        </div>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        with open(self.html_out, 'w') as f: f.write(html_content)

    def open_html(self):
        if os.path.exists(self.html_out):
            webbrowser.open(f"file://{os.path.abspath(self.html_out)}")

    def open_csv(self):
        if os.path.exists(self.csv_out):
            os.system(f"xdg-open {self.csv_out}" if os.name != 'nt' else f"start {self.csv_out}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SkopeGUI(root)
    root.mainloop()