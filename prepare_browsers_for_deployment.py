#!/usr/bin/env python3
"""
Prepare Playwright browsers for deployment alongside the EXE.
Run this on a machine with internet to download browsers, then copy the 'browsers' 
folder to the same directory as openweb.exe on offline machines.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def main():
    script_dir = Path(__file__).parent
    browsers_dir = script_dir / 'browsers'
    local_browsers_dir = browsers_dir / '.local-browsers'
    
    print("=" * 70)
    print("Playwright Browsers Preparation for Offline Deployment")
    print("=" * 70)
    
    # Step 1: Install Playwright browsers
    print("\n[1/3] Installing Playwright browsers to temporary location...")
    try:
        # Create a temporary environment for browser installation
        env = os.environ.copy()
        env['PLAYWRIGHT_BROWSERS_PATH'] = str(local_browsers_dir)
        
        # Ensure the directory exists
        local_browsers_dir.mkdir(parents=True, exist_ok=True)
        
        result = subprocess.run(
            [sys.executable, '-m', 'playwright', 'install', 'chromium'],
            env=env,
            capture_output=False,
            text=True,
            timeout=600
        )
        
        if result.returncode != 0:
            print("✗ Failed to install Playwright browsers")
            return False
        
        print("✓ Playwright browsers installed successfully")
        
    except Exception as e:
        print(f"✗ Error installing browsers: {e}")
        return False
    
    # Step 2: Verify browsers are present
    print("\n[2/3] Verifying browser files...")
    if not local_browsers_dir.exists():
        print(f"✗ Browsers directory not created: {local_browsers_dir}")
        return False
    
    browser_files = list(local_browsers_dir.glob('**/ffmpeg-*'))
    if not browser_files:
        print("✗ No browser files found")
        return False
    
    print(f"✓ Found {len(browser_files)} browser resources")
    
    # Step 3: Calculate size
    print("\n[3/3] Calculating deployment package size...")
    total_size = sum(f.stat().st_size for f in local_browsers_dir.rglob('*') if f.is_file())
    size_mb = total_size / (1024 * 1024)
    
    print(f"✓ Total browsers size: {size_mb:.1f} MB")
    
    print("\n" + "=" * 70)
    print("✓ DEPLOYMENT READY!")
    print("=" * 70)
    print(f"\nDeployment package location: {browsers_dir}")
    print(f"\nNext steps for offline deployment:")
    print(f"  1. Copy the 'browsers' folder to the same directory as openweb.exe")
    print(f"  2. Users can now run openweb.exe without internet")
    print(f"\nDirectory structure on target machine should be:")
    print(f"  D:\\MyDeployment\\")
    print(f"  ├── openweb.exe ({os.path.getsize(script_dir / 'dist' / 'openweb.exe') / (1024*1024):.0f} MB)")
    print(f"  └── browsers\\          ({size_mb:.0f} MB)")
    print(f"\nThe EXE will automatically find browsers in the same directory.")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
