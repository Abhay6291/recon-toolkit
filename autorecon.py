# autorecon.py

import os
from urllib.parse import urlparse

from modules import subdomains, probing, ports, waybackurl, ferox, fuff
from modules.common import WORDLIST, new_run_dir, valid_domain, valid_url
from banner import show_banner

def main():
    print("\nChoose a tool:")
    print("1. Subfinder (Subdomain Enumeration)")
    print("2. HTTPX (Live Host Discovery)")
    print("3. Nmap (Port Scanning)")
    print("4. FFUF (Directory and parameter fuzzing/brute-forcing)")
    print("5. Waybackurls (Historical URLs)")
    print("6. Feroxbuster (Content Discovery)")
    print("7. Run All")

    choice = input("\nEnter Choice (1/2/3/4/5/6/7): ").strip()

    if choice not in ['1', '2', '3', '4', '5', '6', '7']:
        print("[-] Invalid choice.")
        return

    domain = run_dir = ""

    # Ask for domain only if needed
    if choice in ['1', '3', '5', '7']:
        domain = input("Enter target domain: ").strip().lower()
        if not valid_domain(domain):
            print("[-] Invalid domain. Use a form like example.com (no http://).")
            return
        run_dir = new_run_dir(domain)

    # Subfinder
    if choice in ['1', '7']:
        subdomains_file = subdomains.run_subfinder(domain, run_dir)

    # HTTPX
    if choice == '2':
        print("Hint: usually output/<domain>/<timestamp>/subdomains.txt")
        input_file = input("Enter path to input file for HTTPX: ").strip()
        if not os.path.isfile(input_file):
            print(f"[-] Input file not found: {input_file}")
            return
        probing.run_httpx(input_file, os.path.dirname(input_file) or ".")
    elif choice == '7':
        probing.run_httpx(subdomains_file, run_dir)

    # Nmap
    if choice in ['3', '7']:
        print("\nChoose a Scan Type:")
        print("1. Fast Scan (nmap -F)")
        print("2. Specific Ports (nmap -p)")
        print("3. All Ports (nmap -p 1-65535)")
        print("4. Top Ports (nmap --top-ports)")
        print("5. Aggressive Scan (nmap -A)")
        scan_type = input("Enter scan type (1/2/3/4/5): ").strip()
        ports.run_nmap(domain, run_dir, scan_type)

    # FFUF
    if choice in ['4', '7']:
        fuzz("FFUF", fuff.run_ffuf, run_dir)

    # Waybackurls
    if choice in ['5', '7']:
        waybackurl.run_wayback(domain, run_dir)

    # Feroxbuster
    if choice in ['6', '7']:
        fuzz("Feroxbuster", ferox.run_feroxbuster, run_dir)

    if choice == '7':
        print(f"\n[+] Full recon workflow ended. Check {run_dir} and any [!] messages above.")


def fuzz(tool, runner, run_dir):
    print(f"\nChoose {tool} input method:")
    print("1. Use live.txt (Multiple URLs)")
    print("2. Enter single URL manually")
    method = input("Enter input method (1/2): ").strip()

    if method == "1":
        # In a full run we already know where live.txt is
        live_file = f"{run_dir}/live.txt" if run_dir else input("Path to live.txt: ").strip()
        if not os.path.isfile(live_file):
            print(f"[-] {live_file} not found. Run HTTPX first.")
            return
        with open(live_file) as f:
            for url in f:
                if url.strip():
                    runner(url.strip(), WORDLIST, os.path.dirname(live_file) or ".")
    elif method == "2":
        url = input("Enter the URL (e.g. https://example.com): ").strip()
        if not valid_url(url):
            print("[-] Invalid URL.")
            return
        runner(url, WORDLIST, run_dir or new_run_dir(urlparse(url).hostname))
    else:
        print(f"[-] Invalid {tool} input option.")


if __name__ == "__main__":
    try:
        show_banner()
        main()
    except KeyboardInterrupt:
        exit(0)
