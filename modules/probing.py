import os

from modules.common import run


def run_httpx(input_file, run_dir):
    print("\n[+] Running HTTPX for live hosts")
    live_file = os.path.join(run_dir, "live.txt")
    if not os.path.isfile(input_file):
        print(f"[!] Input file not found: {input_file}")
    elif run(["httpx", "-l", input_file, "-silent", "-o", live_file]):
        print(f"\n[+] HTTPX finished. Live hosts: {live_file}")
    return live_file
