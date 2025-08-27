import subprocess
import os
import hashlib
import tkinter as tk
from tkinter import messagebox, scrolledtext
import threading

AVML_EXEC = "./avml-linux-amd64"  # Path to AVML binary in current directory
OUTPUT_PATH = os.path.join(os.getcwd(), "memdump.raw")  # Dump in current directory


class MemDumperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Linux Memory Dumper (using AVML)")
        self.root.geometry("600x400")

        self.start_button = tk.Button(root, text="Start Memory Dump", command=self.start_dump)
        self.start_button.pack(pady=10)

        self.text_output = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=20)
        self.text_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Check root on startup
        if not self.check_root():
            self.log("[!] Error: This program must be run as root.")
            messagebox.showerror("Permission Error", "Please run this app with sudo (as root).")
            root.destroy()

    def log(self, message):
        self.text_output.insert(tk.END, message + "\n")
        self.text_output.see(tk.END)
        self.root.update_idletasks()

    def check_root(self):
        return os.geteuid() == 0

    def dump_memory(self):
        if not os.path.isfile(AVML_EXEC):
            self.log(f"[!] Error: AVML executable not found at '{AVML_EXEC}'")
            return

        self.log("[*] Starting memory dump using AVML...")
        try:
            result = subprocess.run([AVML_EXEC, OUTPUT_PATH], capture_output=True, text=True, check=True)
            if result.stdout:
                self.log(result.stdout.strip())
            if result.stderr:
                self.log(result.stderr.strip())

            if os.path.isfile(OUTPUT_PATH):
                size = os.path.getsize(OUTPUT_PATH)
                self.log(f"[+] Memory dumped to: {OUTPUT_PATH}")
                self.log(f"[+] Dump file size: {size:,} bytes")
            else:
                self.log("[!] Error: Dump file not created.")
        except subprocess.CalledProcessError as e:
            self.log("[!] AVML failed to run.")
            if e.stderr:
                self.log(f"    STDERR: {e.stderr.strip()}")

    def compute_sha256(self):
        self.log("[*] Computing SHA256 of dump file...")
        sha256 = hashlib.sha256()
        try:
            with open(OUTPUT_PATH, "rb") as f:
                while chunk := f.read(8192):
                    sha256.update(chunk)
            self.log(f"[+] SHA256: {sha256.hexdigest()}")
        except FileNotFoundError:
            self.log("[!] Memory dump not found, can't compute SHA256.")

    def start_dump(self):
        def task():
            self.start_button.config(state=tk.DISABLED)
            self.dump_memory()
            self.compute_sha256()
            self.start_button.config(state=tk.NORMAL)

        threading.Thread(target=task).start()


if __name__ == "__main__":
    print("Launching Memory Dumper GUI...")
    root = tk.Tk()
    app = MemDumperGUI(root)
    root.mainloop()

