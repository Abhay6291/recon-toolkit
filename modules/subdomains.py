from modules.common import run


def run_subfinder(domain, run_dir):
    print(f"\n[+] Running Subfinder on {domain}")
    output_file = f"{run_dir}/subdomains.txt"
    if run(["subfinder", "-d", domain, "-silent", "-o", output_file]):
        print(f"\n[+] Subfinder finished. Results: {output_file}")
    return output_file
