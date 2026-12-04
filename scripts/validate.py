#!/usr/bin/env python3
"""Checks connected-app.json against the rules Google Connected Console states for a connected app.

Rules: https://developers.google.com/connected-apps/gpc/prerequisites and .../perform-the-steps (App details), and the
OAuth 2.1 guide (the redirect URIs to allow). Prints every problem and exits 1 if there is any.
"""
import json
import re
import struct
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
GOOGLE_REDIRECTS = {
    "https://oauth-redirect.googleusercontent.com/r/*",
    "https://oauth-redirect-sandbox.googleusercontent.com/r/*",
    "https://oauth-redirect-test.googleusercontent.com/r/*",
    "https://oauth-redirect.googleusercontent.com/a/*",
    "https://oauth-redirect-sandbox.googleusercontent.com/a/*",
    "https://oauth-redirect-test.googleusercontent.com/a/*",
}
NUMBERED = re.compile(r"^\s*\d+[.)]\s")
QUOTES = ('"', "'", "\u201c", "\u2018")


def png_size(path: Path):
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def check(app: dict) -> list[str]:
    problems: list[str] = []
    name = app.get("name", "")
    if not name:
        problems.append("name is empty")

    description = app.get("description", "")
    words = len(description.split())
    if not description or words >= 30:
        problems.append(f"description must be one sentence under 30 words, it has {words}")
    if len(re.findall(r"[.!?](\s|$)", description)) != 1:
        problems.append("description must be a single sentence")

    capabilities = app.get("capabilities", [])
    if len(capabilities) < 3:
        problems.append(f"at least 3 capabilities are required, there are {len(capabilities)}")
    if len(set(capabilities)) != len(capabilities):
        problems.append("capabilities repeat")
    for each in capabilities:
        if NUMBERED.match(each) or each[:1].isdigit():
            problems.append(f"capability starts with a number: {each!r}")

    prompts = app.get("examplePrompts", [])
    if len(prompts) < 3:
        problems.append(f"at least 3 example prompts are required, there are {len(prompts)}")
    lead = sum(1 for each in prompts if each.startswith("@" + name + " "))
    natural = sum(1 for each in prompts if name in each and not each.startswith("@"))
    if lead < 2:
        problems.append(f"at least 2 prompts must start with @{name}, {lead} do")
    if natural < 1:
        problems.append(f"at least 1 prompt must mention {name} without starting with it, {natural} do")
    for each in prompts:
        if NUMBERED.match(each) or each.startswith(QUOTES) or each.endswith(QUOTES):
            problems.append(f"prompt is numbered or in quotation marks: {each!r}")

    for key in ("mcpEndpoint", "termsOfServiceUrl", "privacyPolicyUrl", "websiteUrl"):
        parsed = urlparse(app.get(key, ""))
        if parsed.scheme != "https" or not parsed.netloc:
            problems.append(f"{key} must be an https URL")
    authorization = app.get("authorization", {})
    for key in ("authorizationServer", "protectedResourceMetadata"):
        if urlparse(authorization.get(key, "")).scheme != "https":
            problems.append(f"authorization.{key} must be an https URL")
    if authorization.get("pkce") != "S256":
        problems.append("authorization.pkce must be S256 (PKCE is mandatory for OAuth 2.1)")
    if set(authorization.get("allowedRedirectUris", [])) != GOOGLE_REDIRECTS:
        problems.append("authorization.allowedRedirectUris must be exactly the six Google redirect URI patterns")
    if app.get("connectionType") != "MCP server":
        problems.append("connectionType must be 'MCP server'")

    icon = ROOT / app.get("icon", "")
    size = png_size(icon) if icon.is_file() else None
    if size != (512, 512):
        problems.append(f"icon must be a 512x512 PNG, {icon.name} is {size}")
    elif icon.stat().st_size > 1024 * 1024:
        problems.append("icon must be at most 1 MB")

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    top = re.search(r"^## (\d+\.\d+\.\d+)", changelog, re.M)
    if not top or top.group(1) != app.get("version"):
        problems.append(f"version {app.get('version')} is not the top entry of CHANGELOG.md ({top.group(1) if top else None})")
    return problems


def main() -> int:
    app = json.loads((ROOT / "connected-app.json").read_text(encoding="utf-8"))
    problems = check(app)
    for each in problems:
        print("problem:", each)
    if not problems:
        print("connected-app.json satisfies the rules Google states")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
