<div align="center">

# CodexBD DevKit

**All-in-One 20-Tool Termux Developer Hub with Boxed CLI UI**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-000000?style=for-the-badge&logo=gnubash&logoColor=00f5d4)](https://termux.dev/)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)

**Developer:** Khokon Talukdar (`CodexBD`)  
[Facebook](https://www.facebook.com/Khokon.talukder.2026) • [GitHub](https://github.com/codexbd04)

</div>

---

## Single-Command Install & Setup (Termux)

```bash
pkg update -y && pkg install -y python git curl openssh nano && curl -fsSL https://raw.githubusercontent.com/codexbd04/CodexBD-DevKit/main/install.sh | bash
```

> **Zero External Pip Dependencies:** `codex_devkit.py` uses Python 3 standard library modules only.

### Load Alias & Launch
```bash
source ~/.bashrc && devkit
```

### Subsequent Launch
```bash
devkit
```

---

## Included Tools (01–20)

| # | Tool | Command Hint | Description |
| :-: | :--- | :--- | :--- |
| **01** | URL Inspector | `curl -I target` | Headers & status |
| **02** | HTTP Tester | `POST / GET ping` | Latency check |
| **03** | DNS & IP | `resolve host` | IP records |
| **04** | SSL Check | `tls :443 cert` | Expiry info |
| **05** | Port Scan | `tcp ports` | Open services |
| **06** | JSON Format | `jq -S .` | Pretty & check |
| **07** | JSON Keys | `walk paths` | Schema view |
| **08** | JWT Decode | `b64 payload` | Token inspect |
| **09** | Regex Test | `re.findall()` | Match pattern |
| **10** | Tag Count | `html stats` | Top elements |
| **11** | Diff Check | `diff -u a b` | File compare |
| **12** | Codec Tool | `b64/url/hex` | Encode/decode |
| **13** | Hash Gen | `sha256sum` | MD5/SHA1/256 |
| **14** | Key Gen | `secrets.hex` | API & pass |
| **15** | Env Scan | `scan .env` | Leak check |
| **16** | GH Repo | `gh api repo` | Stars & lang |
| **17** | HTML Init | `index.html` | Starter app |
| **18** | Sketchware | `Toast snippet` | Java helper |
| **19** | Web Server | `http.server` | Local host |
| **20** | Size Map | `du -ah` | Largest files |

- **`(00) Exit`**: Cleanly exits the hub and returns to your shell prompt.

---

## Repository Structure

```text
CodexBD-DevKit/
├── .gitignore
├── LICENSE
├── README.md
├── codex_devkit.py
└── install.sh
```

---

## License

This project is licensed under the [MIT License](LICENSE).
