import re

from modules.common import run


def run_nmap(domain, run_dir, scan_type):
    scans = {
        "1": (["-F"], "fast"),
        "3": (["-p", "1-65535"], "all_ports"),
        "4": (["--top-ports", "100"], "top_ports"),
        "5": (["-A"], "aggressive"),
    }
    if scan_type == "2":
        ports = input("Enter specific ports (e.g., 80,443 or 22-100): ").strip()
        if not re.fullmatch(r"[0-9][0-9,-]*", ports):
            print("[!] Invalid port list")
            return
        scans["2"] = (["-p", ports], "specific_ports")
    if scan_type not in scans:
        print("[!] Invalid scan type selected")
        return

    options, label = scans[scan_type]
    output_file = f"{run_dir}/nmap_{label}.txt"
    print(f"\n[+] Running nmap on {domain}")
    if run(["nmap", *options, "-oN", output_file, domain]):
        print(f"\n[+] Nmap finished. Results: {output_file}")
