"""Shared helpers: input checks and safe command running."""
import os
import re
import shutil
import subprocess
import time
from urllib.parse import urlparse

WORDLIST = "/usr/share/wordlists/dirb/common.txt"
HOST_RE = re.compile(r"([A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z0-9-]*[A-Za-z0-9]")


def valid_domain(value):
    return bool(HOST_RE.fullmatch(value))


def valid_url(value):
    try:
        parsed = urlparse(value)
        host = parsed.hostname or ""
    except ValueError:
        return False
    return parsed.scheme in ("http", "https") and (valid_domain(host) or host == "localhost")


def new_run_dir(target):
    path = os.path.join("output", target, time.strftime("%Y-%m-%d_%H-%M-%S"))
    os.makedirs(path, exist_ok=True)
    return path


def safe_name(url):
    return re.sub(r"[^A-Za-z0-9]+", "_", url).strip("_")[:100]


def run(cmd, **kwargs):
    """Run a command given as a list (no shell). Return True only on success."""
    name = cmd[0]
    if not shutil.which(name):
        print(f"[!] {name} is not installed or not in PATH")
        return False
    code = subprocess.run(cmd, **kwargs).returncode
    if code != 0:
        print(f"[!] {name} failed (exit code {code})")
    return code == 0
