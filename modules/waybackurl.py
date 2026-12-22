from modules.common import run


def run_wayback(domain, run_dir):
    print(f"\n[+] Running waybackurls on {domain}")
    output_file = f"{run_dir}/wayback.txt"
    with open(output_file, "w") as out:
        if run(["waybackurls"], input=domain + "\n", text=True, stdout=out):
            print(f"\n[+] Waybackurls finished. Results: {output_file}")
