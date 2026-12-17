"""Kiểm repo công khai không chứa bí mật, địa chỉ máy hay tên dịch vụ thật.

Lưới an toàn chỉ siết: lỗi thì CI đỏ, người sửa. Quét mọi file git đang theo dõi.

- Bí mật: khoá riêng, token GitHub/Anthropic/AWS/Slack/Telegram, khoá age, gán giá trị thật cho trường mật khẩu/token.
- Địa chỉ: IPv4 ngoài loopback và dải dành cho tài liệu (RFC 5737).
- Tên miền: chỉ cho phép miền ví dụ và miền công cụ công khai trong ALLOWED_DOMAINS.
- Tên thật: danh sách từ cấm lấy từ biến môi trường FORBIDDEN_TERMS (mỗi dòng một từ, đặt bằng secret của CI), để
  chính danh sách này không nằm trong repo.

Chạy: python3 scripts/check_public.py [file...]
"""

from __future__ import annotations

import ipaddress
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

SECRET_PATTERNS: dict[str, re.Pattern[str]] = {
    "khoá riêng": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "token GitHub": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "khoá Anthropic": re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}"),
    "khoá API dạng sk-": re.compile(r"\bsk-[A-Za-z0-9]{32,}\b"),
    "khoá AWS": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "token Slack": re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
    "token bot Telegram": re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b"),
    "khoá age": re.compile(r"\bAGE-SECRET-KEY-1[0-9A-Z]{20,}"),
}

# `password = "…"`, `"token": "…"`: giá trị phải là tên bí mật, biến môi trường hay chỗ trống để điền.
ASSIGNED_SECRET = re.compile(
    r"""(?ix)
    ["']?[a-z0-9_]*(?:password|passwd|token|secret|api_key|apikey)[a-z0-9_]*["']?
    \s*[:=]\s*
    ["']([^"']+)["']
    """
)
PLACEHOLDER = re.compile(r"^(?:secret://[a-z0-9-]+|\$\{[A-Za-z0-9_:\-./]*\}|<[^>]*>|…|\.\.\.)$")

IPV4 = re.compile(r"(?<![\d.])(\d{1,3}(?:\.\d{1,3}){3})(?![\d.])")
ALLOWED_NETWORKS = [
    ipaddress.ip_network(n)
    for n in ("127.0.0.0/8", "0.0.0.0/32", "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")
]

# Chỉ xét tên có đuôi miền phổ biến, để tên file (`SKILL.md`, `plugin.json`) không bị nhầm.
TLDS = "com|net|org|io|dev|app|ai|cloud|co|me|vn|xyz|info|biz|tech|site|online|sh|so|gg|tv|us|uk|de|jp|sg"
DOMAIN = re.compile(rf"\b((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+(?:{TLDS}))\b", re.IGNORECASE)
ALLOWED_DOMAINS = (
    "example.com",
    "example.org",
    "example.net",
    "github.com",
    "githubusercontent.com",
    "ghcr.io",
    "anthropic.com",
    "claude.ai",
    "claude.com",
    "modelcontextprotocol.io",
)


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    rule: str
    text: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.rule}: {self.text}"


def mask(value: str) -> str:
    """Không in lại bí mật vào log CI."""
    return value if len(value) <= 6 else f"{value[:3]}…{value[-2:]}"


def allowed_domain(name: str) -> bool:
    name = name.lower()
    return any(name == d or name.endswith("." + d) for d in ALLOWED_DOMAINS)


def allowed_ip(text: str) -> bool:
    try:
        address = ipaddress.ip_address(text)
    except ValueError:
        return True  # không phải địa chỉ (vd số phiên bản 999.1.2.3)
    return any(address in n for n in ALLOWED_NETWORKS)


def scan_line(line: str, forbidden: list[str]) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    for rule, pattern in SECRET_PATTERNS.items():
        found += [(rule, mask(m.group(0))) for m in pattern.finditer(line)]
    for m in ASSIGNED_SECRET.finditer(line):
        if not PLACEHOLDER.match(m.group(1).strip()):
            found.append(("giá trị bí mật ghi thẳng", mask(m.group(1))))
    found += [("địa chỉ IP", m.group(1)) for m in IPV4.finditer(line) if not allowed_ip(m.group(1))]
    found += [("tên miền không phải ví dụ", m.group(1)) for m in DOMAIN.finditer(line) if not allowed_domain(m.group(1))]
    lowered = line.lower()
    found += [("từ cấm (FORBIDDEN_TERMS)", mask(term)) for term in forbidden if term in lowered]
    return found


def scan_text(path: str, text: str, forbidden: list[str]) -> list[Finding]:
    return [
        Finding(path, number, rule, shown)
        for number, line in enumerate(text.splitlines(), start=1)
        for rule, shown in scan_line(line, forbidden)
    ]


def forbidden_terms(raw: str | None) -> list[str]:
    return [t.strip().lower() for t in (raw or "").splitlines() if t.strip()]


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], check=True, capture_output=True).stdout
    return [p for p in out.decode().split("\0") if p]


def main(argv: list[str]) -> int:
    forbidden = forbidden_terms(os.environ.get("FORBIDDEN_TERMS"))
    if not forbidden:
        print("lưu ý: FORBIDDEN_TERMS rỗng, không kiểm tên dịch vụ thật", file=sys.stderr)
    findings: list[Finding] = []
    for path in argv or tracked_files():
        try:
            text = Path(path).read_text(encoding="utf-8")
        except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
            continue
        findings += scan_text(path, text, forbidden)
    for finding in findings:
        print(finding)
    if findings:
        print(f"\n{len(findings)} chỗ cần sửa: repo này công khai.", file=sys.stderr)
        return 1
    print("không thấy bí mật, địa chỉ hay tên thật")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
