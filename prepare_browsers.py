#!/usr/bin/env python3
"""
Prepare Playwright browsers for offline deployment
Copies the browser binaries from the Playwright installation to a local folder
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

def main():
    # Get paths
    user_home = os.path.expanduser("~")
    playwright_browsers_src = os.path.join(user_home, '.playwright', '.local-browsers')
    current_dir = os.getcwd()
    browsers_dest = os.path.join(current_dir, 'browsers', '.local-browsers')
    
    print(f"Preparing Playwright browsers for offline deployment...")
    print(f"Source: {playwright_browsers_src}")
    print(f"Destination: {browsers_dest}")
    
    # Step 1: Ensure Playwright browsers are installed
    print("\n[Step 1] Installing Playwright browsers...")
    result = subprocess.run(
        [sys.executable, '-m', 'playwright', 'install', 'chromium'],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"✗ Failed to install Playwright browsers")
        print(result.stderr)
        return False
    
    print("✓ Playwright browsers installed")
    
    # Step 2: Verify source exists
    if not os.path.exists(playwright_browsers_src):
        print(f"✗ Source browsers folder not found: {playwright_browsers_src}")
        return False
    
    print(f"✓ Source browsers folder found")
    
    # Step 3: Copy browsers folder
    print(f"\n[Step 2] Copying browsers to {browsers_dest}...")
    
    # Remove existing destination if it exists
    if os.path.exists(browsers_dest):
        shutil.rmtree(browsers_dest)
        print("  Removed old browsers folder")
    
    # Create parent directory
    os.makedirs(os.path.dirname(browsers_dest), exist_ok=True)
    
    # Copy the folder
    try:
        shutil.copytree(playwright_browsers_src, browsers_dest)
        print(f"✓ Successfully copied browsers folder")
    except Exception as e:
        print(f"✗ Failed to copy browsers: {e}")
        return False
    
    # Step 4: Verify
    print(f"\n[Step 3] Verifying...")
    if os.path.exists(browsers_dest):
        size_mb = sum(os.path.getsize(os.path.join(dirpath, filename))
                      for dirpath, dirnames, filenames in os.walk(browsers_dest)
                      for filename in filenames) / (1024 * 1024)
        print(f"✓ Browsers folder ready! Size: {size_mb:.1f} MB")
        print(f"\nYou can now:")
        print(f"1. Build your EXE: pyinstaller openweb.spec")
        print(f"2. Copy openweb.exe and the 'browsers' folder to the same directory")
        print(f"3. Run openweb.exe on offline machines")
        return True
    else:
        print(f"✗ Browsers folder not found after copy")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
