import os
import sys
import time
import urllib.request
import subprocess
import webbrowser

def get_base_dir():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def wait_for_odoo(url, timeout=90):
    start = time.time()
    while time.time() - start < timeout:
        try:
            with urllib.request.urlopen(url, timeout=3) as resp:
                if resp.status in (200, 302, 303):
                    return True
        except Exception:
            time.sleep(2)
    return False

def main():
    base_dir = get_base_dir()
    os.chdir(base_dir)

    print("Starting NEXUS-ERP-19 services...")
    subprocess.run(["docker", "compose", "up", "-d"], check=False)

    url = "http://localhost:8069/web/login"
    print("Waiting for Odoo server to be ready...")
    if wait_for_odoo(url):
        print("Opening NEXUS-ERP-19...")
        webbrowser.open(url)
    else:
        print("Server timeout. Please check Docker Desktop or run 'docker compose logs'.")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()