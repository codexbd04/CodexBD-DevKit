#!/usr/bin/env python3
import base64
import hashlib
import http.server
import json
import os
import re
import secrets
import shutil
import socket
import ssl
import string
import sys
import threading
import time
import urllib.parse
import urllib.request

CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BLUE = "\033[94m"
BOLD = "\033[1m"
DIM = "\033[90m"
RESET = "\033[0m"

DEV_NAME = "Khokon Talukdar"
BRAND = "CodexBD"
CONTACT = "https://www.facebook.com/Khokon.talukder.2026"

CODEXBD_LOGO = [
    "  ██████╗  ██████╗  ██████╗  ███████╗██╗  ██╗██████╗  ██████╗ ",
    " ██╔════╝ ██╔═══██╗ ██╔══██╗ ██╔════╝╚██╗██╔╝██╔══██╗ ██╔══██╗",
    " ██║      ██║   ██║ ██║  ██║ █████╗   ╚███╔╝ ██████╔╝ ██║  ██║",
    " ██║      ██║   ██║ ██║  ██║ ██╔══╝   ██╔██╗ ██╔══██╗ ██║  ██║",
    " ╚██████╗ ╚██████╔╝ ██████╔╝ ███████╗██╔╝ ██╗██████╔╝ ██████╔╝",
    "  ╚═════╝  ╚═════╝  ╚═════╝  ╚══════╝╚═╝  ╚═╝╚═════╝  ╚═════╝ ",
]

ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")

def vlen(s: str) -> int:
    return len(ANSI_RE.sub("", s))

def pad_ansi(s: str, width: int, align: str = "left") -> str:
    diff = width - vlen(s)
    if diff <= 0:
        return s
    if align == "right":
        return " " * diff + s
    if align == "center":
        l = diff // 2
        return " " * l + s + " " * (diff - l)
    return s + " " * diff

def read_tty_input(prompt_text: str) -> str:
    try:
        if sys.stdin.isatty():
            return input(prompt_text)
        with open("/dev/tty", "r", encoding="utf-8", errors="ignore") as tty:
            sys.stdout.write(prompt_text)
            sys.stdout.flush()
            line = tty.readline()
            if line == "":
                raise EOFError
            return line.rstrip("\r\n")
    except OSError:
        return input(prompt_text)

def normalize_url(u):
    u = u.strip()
    return u if u.startswith(("http://", "https://")) else "https://" + u

def url_inspector():
    url = normalize_url(read_tty_input(f"{YELLOW}URL: {RESET}"))
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "CodexBD-DevKit/2.9"})
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"{GREEN}Status:{RESET} {r.status} {r.reason}")
            for h in ["Server", "Content-Type", "Content-Length", "Strict-Transport-Security", "X-Frame-Options", "X-Content-Type-Options"]:
                if h in r.headers:
                    print(f"  {CYAN}{h}:{RESET} {r.headers[h]}")
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def http_method_tester():
    url = normalize_url(read_tty_input(f"{YELLOW}URL: {RESET}"))
    method = (read_tty_input(f"{YELLOW}Method (GET/POST/HEAD) [GET]: {RESET}").strip().upper() or "GET")
    data = read_tty_input(f"{YELLOW}Body (optional): {RESET}").encode() if method == "POST" else None
    t0 = time.time()
    try:
        req = urllib.request.Request(url, data=data, method=method, headers={"User-Agent": "CodexBD-DevKit/2.9"})
        with urllib.request.urlopen(req, timeout=10) as r:
            ms = int((time.time() - t0) * 1000)
            print(f"{GREEN}{method} -> {r.status} ({ms} ms){RESET}")
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def dns_ip_lookup():
    host = read_tty_input(f"{YELLOW}Domain: {RESET}").strip()
    try:
        infos = socket.getaddrinfo(host, None)
        ips = sorted({i[4][0] for i in infos})
        print(f"{GREEN}Resolved IPs:{RESET} {', '.join(ips)}")
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def ssl_checker():
    host = read_tty_input(f"{YELLOW}Domain (e.g. github.com): {RESET}").strip()
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((host, 443), timeout=8) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
                print(f"{GREEN}Issuer:{RESET} {cert.get('issuer')}")
                print(f"{GREEN}Not After:{RESET} {cert.get('notAfter')}")
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def port_scanner():
    host = read_tty_input(f"{YELLOW}Host [127.0.0.1]: {RESET}").strip() or "127.0.0.1"
    ports = [21, 22, 53, 80, 443, 3000, 4000, 5000, 8000, 8080, 8443]
    for p in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            if s.connect_ex((host, p)) == 0:
                print(f"  {GREEN}[OPEN]{RESET} {p}")

def json_tool():
    raw = read_tty_input(f"{YELLOW}Paste JSON or file path: {RESET}").strip()
    if os.path.isfile(raw):
        raw = open(raw, encoding="utf-8").read()
    try:
        obj = json.loads(raw)
        print(json.dumps(obj, indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"{RED}Invalid JSON:{RESET} {e}")

def json_keys_tool():
    raw = read_tty_input(f"{YELLOW}Paste JSON: {RESET}").strip()
    try:
        obj = json.loads(raw)
        def walk(x, prefix=""):
            if isinstance(x, dict):
                for k, v in x.items():
                    walk(v, f"{prefix}.{k}" if prefix else k)
            elif isinstance(x, list):
                print(f"  {CYAN}{prefix}[{len(x)}]{RESET}")
            else:
                print(f"  {GREEN}{prefix}{RESET} = {x}")
        walk(obj)
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def jwt_decoder():
    token = read_tty_input(f"{YELLOW}JWT Token: {RESET}").strip()
    parts = token.split(".")
    if len(parts) < 2:
        print(f"{RED}Invalid JWT{RESET}")
        return
    for idx, label in enumerate(["Header", "Payload"]):
        seg = parts[idx] + "=" * (-len(parts[idx]) % 4)
        try:
            data = json.loads(base64.urlsafe_b64decode(seg).decode())
            print(f"{GREEN}{label}:{RESET}\n{json.dumps(data, indent=2)}")
        except Exception as e:
            print(f"{RED}{label} decode error:{RESET} {e}")

def regex_tester():
    pat = read_tty_input(f"{YELLOW}Regex: {RESET}")
    txt = read_tty_input(f"{YELLOW}Text: {RESET}")
    try:
        m = re.findall(pat, txt)
        print(f"{GREEN}Matches ({len(m)}):{RESET} {m}")
    except re.error as e:
        print(f"{RED}Error:{RESET} {e}")

def tag_counter():
    path = read_tty_input(f"{YELLOW}HTML/XML file path: {RESET}").strip()
    if not os.path.isfile(path):
        print(f"{RED}File not found{RESET}")
        return
    content = open(path, encoding="utf-8", errors="ignore").read()
    tags = re.findall(r"<([a-zA-Z0-9:-]+)", content)
    counts = {}
    for t in tags:
        counts[t.lower()] = counts.get(t.lower(), 0) + 1
    for k, v in sorted(counts.items(), key=lambda x: -x[1])[:15]:
        print(f"  {CYAN}<{k}>{RESET}: {v}")

def diff_compare():
    f1 = read_tty_input(f"{YELLOW}File 1 path: {RESET}").strip()
    f2 = read_tty_input(f"{YELLOW}File 2 path: {RESET}").strip()
    try:
        a = set(open(f1, encoding="utf-8", errors="ignore").read().splitlines())
        b = set(open(f2, encoding="utf-8", errors="ignore").read().splitlines())
        print(f"{GREEN}Only in File 2:{RESET} {list(b - a)[:20]}")
        print(f"{RED}Only in File 1:{RESET} {list(a - b)[:20]}")
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def codec_tool():
    print("1) b64enc  2) b64dec  3) urlenc  4) urldec  5) hexenc")
    c = read_tty_input("Select: ").strip()
    s = read_tty_input("Text: ")
    ops = {
        "1": lambda x: base64.b64encode(x.encode()).decode(),
        "2": lambda x: base64.b64decode(x.encode()).decode(errors="replace"),
        "3": lambda x: urllib.parse.quote(x),
        "4": lambda x: urllib.parse.unquote(x),
        "5": lambda x: x.encode().hex(),
    }
    try:
        print(ops[c](s))
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def hash_tool():
    s = read_tty_input(f"{YELLOW}Text: {RESET}").encode()
    print("MD5   :", hashlib.md5(s).hexdigest())
    print("SHA1  :", hashlib.sha1(s).hexdigest())
    print("SHA256:", hashlib.sha256(s).hexdigest())

def secret_gen():
    n = int(read_tty_input(f"{YELLOW}Length [32]: {RESET}").strip() or "32")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    pwd = "".join(secrets.choice(alphabet) for _ in range(n))
    print(f"{GREEN}Secret:{RESET} {pwd}")
    print(f"{GREEN}API Key:{RESET} cbd_{secrets.token_hex(16)}")

def env_scanner():
    root = read_tty_input(f"{YELLOW}Folder path [.]: {RESET}").strip() or "."
    patterns = [r"(?i)(api[_-]?key|secret|token|password)\s*=\s*['\"]?[A-Za-z0-9_\-\.]{10,}"]
    hits = 0
    for base, _, files in os.walk(root):
        for fn in files:
            if fn.endswith((".py", ".js", ".ts", ".env", ".json", ".sh")):
                fp = os.path.join(base, fn)
                txt = open(fp, encoding="utf-8", errors="ignore").read()
                for p in patterns:
                    if re.search(p, txt):
                        print(f"  {RED}[LEAK?]{RESET} {fp}")
                        hits += 1
                        break
    print(f"Scan complete. Hits: {hits}")

def gh_repo_info():
    repo = read_tty_input(f"{YELLOW}owner/repo (e.g. codexbd04/CodeXBD-Music-Player): {RESET}").strip()
    url = f"https://api.github.com/repos/{repo}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "CodexBD-DevKit/2.9"})
        with urllib.request.urlopen(req, timeout=10) as r:
            d = json.loads(r.read().decode())
            print(f"{GREEN}Name:{RESET} {d.get('full_name')} | {YELLOW}Stars:{RESET} {d.get('stargazers_count')} | {CYAN}Lang:{RESET} {d.get('language')}")
            print(f"{GREEN}Updated:{RESET} {d.get('updated_at')}")
    except Exception as e:
        print(f"{RED}Error:{RESET} {e}")

def scaffold_html():
    name = read_tty_input(f"{YELLOW}Project name [codex-app]: {RESET}").strip() or "codex-app"
    os.makedirs(name, exist_ok=True)
    out = os.path.join(name, "index.html")
    open(out, "w", encoding="utf-8").write(f"""<!doctype html><html><head><meta charset="utf-8"><title>{name}</title></head><body style="background:#05070c;color:#00f5d4;font-family:monospace;padding:2rem"><h1>{name}</h1><p>DEV: {DEV_NAME} ({BRAND})</p></body></html>""")
    print(f"{GREEN}Created:{RESET} {out}")

def sketchware_java():
    cls = read_tty_input(f"{YELLOW}Class/Snippet name [CodexHelper]: {RESET}").strip() or "CodexHelper"
    code = f"""// {BRAND} by {DEV_NAME}
android.widget.Toast.makeText(getApplicationContext(), "{cls} ready", android.widget.Toast.LENGTH_SHORT).show();
"""
    print(f"{GREEN}Sketchware Add Source Directly snippet:{RESET}\n{code}")

def local_server():
    port = int(read_tty_input(f"{YELLOW}Port [8080]: {RESET}").strip() or "8080")
    handler = http.server.SimpleHTTPRequestHandler
    httpd = http.server.ThreadingHTTPServer(("0.0.0.0", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    print(f"{GREEN}Serving at http://127.0.0.1:{port}{RESET}")
    read_tty_input("Press Enter to stop server...")
    httpd.shutdown()

def tree_analyzer():
    root = read_tty_input(f"{YELLOW}Folder [.]: {RESET}").strip() or "."
    items = []
    for base, _, files in os.walk(root):
        for fn in files:
            fp = os.path.join(base, fn)
            try:
                items.append((os.path.getsize(fp), fp))
            except OSError:
                pass
    items.sort(reverse=True)
    for sz, fp in items[:20]:
        print(f"  {CYAN}{sz:>8} B{RESET}  {fp}")

TOOLS = [
    ("URL Inspector", "curl -I target", "Headers & status", url_inspector),
    ("HTTP Tester", "POST / GET ping", "Latency check", http_method_tester),
    ("DNS & IP", "resolve host", "IP records", dns_ip_lookup),
    ("SSL Check", "tls :443 cert", "Expiry info", ssl_checker),
    ("Port Scan", "tcp ports", "Open services", port_scanner),
    ("JSON Format", "jq -S .", "Pretty & check", json_tool),
    ("JSON Keys", "walk paths", "Schema view", json_keys_tool),
    ("JWT Decode", "b64 payload", "Token inspect", jwt_decoder),
    ("Regex Test", "re.findall()", "Match pattern", regex_tester),
    ("Tag Count", "html stats", "Top elements", tag_counter),
    ("Diff Check", "diff -u a b", "File compare", diff_compare),
    ("Codec Tool", "b64/url/hex", "Encode/decode", codec_tool),
    ("Hash Gen", "sha256sum", "MD5/SHA1/256", hash_tool),
    ("Key Gen", "secrets.hex", "API & pass", secret_gen),
    ("Env Scan", "scan .env", "Leak check", env_scanner),
    ("GH Repo", "gh api repo", "Stars & lang", gh_repo_info),
    ("HTML Init", "index.html", "Starter app", scaffold_html),
    ("Sketchware", "Toast snippet", "Java helper", sketchware_java),
    ("Web Server", "http.server", "Local host", local_server),
    ("Size Map", "du -ah", "Largest files", tree_analyzer),
]

def draw_card(num, title, cmd, desc, accent, w):
    inner = w - 2
    badge = f"({num:02d})"
    top = f"{accent}╭{badge}{'─' * max(1, inner - len(badge))}╮{RESET}"
    row1 = f"{accent}│{RESET} " + pad_ansi(f"{BOLD}{title}{RESET}", inner - 2) + f" {accent}│{RESET}"
    row2 = f"{accent}│{RESET} " + pad_ansi(f"{GREEN}{cmd}{RESET}", inner - 2) + f" {accent}│{RESET}"
    row3 = f"{accent}│{RESET} " + pad_ansi(f"{DIM}{desc}{RESET}", inner - 2) + f" {accent}│{RESET}"
    bot = f"{accent}╰{'─' * inner}╯{RESET}"
    return [top, row1, row2, row3, bot]

def draw_pair(idx, card_w, bus_color):
    n1, t1, c1, h1, _ = idx + 1, *TOOLS[idx]
    n2, t2, c2, h2, _ = idx + 2, *TOOLS[idx + 1]
    a1 = CYAN if (idx // 2) % 2 == 0 else BLUE
    a2 = MAGENTA if (idx // 2) % 2 == 0 else GREEN

    left = draw_card(n1, t1, c1, h1, a1, card_w)
    right = draw_card(n2, t2, c2, h2, a2, card_w)

    bus = [
        f"{bus_color}  │ │  {RESET}",
        f"{bus_color}──┤ ├──{RESET}",
        f"{bus_color}  │ │  {RESET}",
        f"{bus_color}──┤ ├──{RESET}",
        f"{bus_color}  │ │  {RESET}",
    ]
    for i in range(5):
        print(f"{left[i]}{bus[i]}{right[i]}")

def draw_center_shell_box(total_w):
    inner = total_w - 2
    title = " CodexBD "
    top = f"{GREEN}╭{title.center(inner, '─')}╮{RESET}"
    empty_row = f"{GREEN}│{' ' * inner}│{RESET}"
    bot = f"{GREEN}╰{'─' * inner}╯{RESET}"

    print(f"{CYAN}{'│ │'.center(total_w)}{RESET}")
    print(top)
    print(empty_row)
    print(bot)
    print(f"{GREEN}{'│ │'.center(total_w)}{RESET}")

def draw_exit_box(total_w):
    box_w = min(total_w, 28)
    inner = box_w - 2
    label = f"{RED}{BOLD}(00) Exit{RESET}"
    top = f"{RED}╭{'─' * inner}╮{RESET}"
    mid = f"{RED}│{RESET}" + pad_ansi(label, inner, "center") + f"{RED}│{RESET}"
    bot = f"{RED}╰{'─' * inner}╯{RESET}"

    print(pad_ansi(f"{GREEN}│{RESET}", total_w, "center"))
    print(pad_ansi(top, total_w, "center"))
    print(pad_ansi(mid, total_w, "center"))
    print(pad_ansi(bot, total_w, "center"))

def draw_hub():
    os.system("clear")
    cols = shutil.get_terminal_size((84, 24)).columns

    if cols >= 66:
        for line in CODEXBD_LOGO:
            print(f"{CYAN}{BOLD}{line.center(cols)}{RESET}")
    else:
        print(f"{CYAN}{BOLD}" + "CODEXBD DEVKIT".center(cols) + f"{RESET}")

    info = f"{GREEN}DEV:{RESET} {DEV_NAME}  {DIM}|{RESET}  {YELLOW}20 Tools{RESET}"
    print(pad_ansi(info, cols, "center"))
    print(pad_ansi(f"{DIM}{CONTACT}{RESET}", cols, "center"))
    print()

    bus_w = 7
    card_w = max(16, min(36, (cols - bus_w) // 2))
    total_w = card_w * 2 + bus_w

    for i in range(0, 10, 2):
        draw_pair(i, card_w, CYAN if i < 6 else GREEN)

    draw_center_shell_box(total_w)

    for i in range(10, 20, 2):
        draw_pair(i, card_w, GREEN if i < 16 else MAGENTA)

    draw_exit_box(total_w)
    return total_w

def main():
    while True:
        try:
            draw_hub()
            lines_up = 32
            prompt = f"{BOLD}{MAGENTA}⚡ {CYAN}CodexBD {GREEN}❯❯ {RESET}"
            sys.stdout.write(f"\033[{lines_up}A\r{GREEN}│{RESET}  {prompt}\033[K")
            sys.stdout.flush()

            ch = read_tty_input("").strip().lower()
            sys.stdout.write(f"\033[{lines_up}B\r\n")
            sys.stdout.flush()

            if ch in ("0", "00", "exit", "q"):
                os.system("clear")
                sys.exit(0)
            if ch.isdigit() and 1 <= int(ch) <= len(TOOLS):
                print()
                TOOLS[int(ch) - 1][3]()
            else:
                print(f"\n{RED}Invalid choice (01-20 or 00){RESET}")
            read_tty_input(f"\n{YELLOW}Press Enter to return...{RESET}")
        except (EOFError, KeyboardInterrupt):
            sys.stdout.write("\033[0m\n")
            sys.exit(0)

if __name__ == "__main__":
    main()
