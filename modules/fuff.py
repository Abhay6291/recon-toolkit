from urllib.parse import urlparse

from modules.common import run, safe_name, valid_url


def run_ffuf(url, wordlist, run_dir):
    if not valid_url(url):
        print(f"[!] Skipping invalid URL: {url}")
        return
    if "FUZZ" not in url:
        if urlparse(url).query:
            print("[!] For parameter fuzzing, put FUZZ where the words should go")
            return
        url = url.rstrip("/") + "/FUZZ"

    print(f"\n[+] Running ffuf on {url}")
    output_file = f"{run_dir}/ffuf_{safe_name(url)}.json"
    if run(["ffuf", "-w", wordlist, "-u", url, "-o", output_file, "-of", "json"]):
        print(f"\n[+] Fuzzing finished. Results: {output_file}")
