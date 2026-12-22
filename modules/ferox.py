from modules.common import run, safe_name, valid_url


def run_feroxbuster(url, wordlist, run_dir):
    if not valid_url(url):
        print(f"[!] Skipping invalid URL: {url}")
        return
    print(f"\n[+] Running Feroxbuster on {url}")
    output_file = f"{run_dir}/ferox_{safe_name(url)}.txt"
    cmd = ["feroxbuster", "-u", url, "-w", wordlist, "-x", "php,html,txt,json", "-o", output_file, "-q"]
    if run(cmd):
        print(f"\n[+] Feroxbuster finished. Results: {output_file}")
