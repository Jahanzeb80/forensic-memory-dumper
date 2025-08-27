#!/bin/bash
echo "[*] Setting up Forensic Memory Dumper..."
sudo apt update
sudo apt install -y python3-tk wget python3-pip

# Install Python dependencies directly
pip3 install volatility3 matplotlib pycryptodome

if [ ! -f "avml-linux-amd64" ]; then
  echo "[*] Downloading AVML..."
  wget https://github.com/microsoft/avml/releases/download/v0.5/avml-linux-amd64
  chmod +x avml-linux-amd64
fi

echo "[+] Setup complete. Run the tool with: python3 main.py"

