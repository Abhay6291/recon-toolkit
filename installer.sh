#!/bin/bash

echo "=============================================="
echo "      Automated Recon Toolkit Installer        "
echo "=============================================="

# Check for root
if [ "$EUID" -ne 0 ]; then 
  echo "[!] Please run as root: sudo ./installer.sh"
  exit
fi

echo "This might take a few minutes... Time to grab a coffee or stretch a bit!"

echo "[+] Updating package lists..."
apt update

echo "[+] Installing essential tools..."
apt install -y golang git python3 python3-pip feroxbuster nmap curl dirb

# Install Go-based recon tools
echo "[+] Installing Subfinder..."
GOBIN=/usr/local/bin go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest

echo "[+] Installing HTTPX..."
GOBIN=/usr/local/bin go install -v github.com/projectdiscovery/httpx/cmd/httpx@latest

echo "[+] Installing FFUF..."
GOBIN=/usr/local/bin go install -v github.com/ffuf/ffuf/v2@latest

echo "[+] Installing waybackurls..."
GOBIN=/usr/local/bin go install -v github.com/tomnomnom/waybackurls@latest

# Python requirements (if any)
if [ -f requirements.txt ]; then
  echo "[+] Installing Python requirements..."
  pip3 install -r requirements.txt
else
  echo "[!] No requirements.txt found — skipping Python dependencies"
fi

# Test installations
echo "[+] Verifying installed tools..."
which subfinder && subfinder -version
which httpx && httpx -version
which ffuf && ffuf -V
which feroxbuster && feroxbuster -V

echo -e "\n[✓] Setup complete! You can now run your toolkit with:"
echo "    python3 autorecon.py"

