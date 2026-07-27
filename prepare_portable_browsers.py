"""
Script to prepare portable Playwright browsers for offline deployment
Run this once to create a 'browsers' folder that can be shipped with your EXE
"""
import os
import sys
import subprocess
import shutil

def prepare_portable_browsers():
    print("=" * 60)
    print("Preparing Portable Playwright Browsers")
    print("=" * 60)
    
    # Create browsers directory
    browsers_dir = os.path.join(os.getcwd(), 'browsers')
    
    # Set environment variable for portable install
    os.environ['PLAYWRIGHT_BROWSERS_PATH'] = browsers_dir
    
    print(f"\n1. Installing browsers to: {browsers_dir}")
    
    # Install chromium to the portable location
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'playwright', 'install', 'chromium'],
            env=os.environ.copy(),
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✓ Chromium browser installed successfully!")
            print(f"\n{result.stdout}")
        else:
            print(f"✗ Installation failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"✗ Error during installation: {e}")
        return False
    
    # Verify installation
    if os.path.exists(browsers_dir):
        size_mb = sum(
            os.path.getsize(os.path.join(dirpath, filename))
            for dirpath, dirnames, filenames in os.walk(browsers_dir)
            for filename in filenames
        ) / (1024 * 1024)
        
        print(f"\n2. Browser package created successfully!")
        print(f"   Location: {browsers_dir}")
        print(f"   Size: {size_mb:.1f} MB")
        print(f"\n3. DEPLOYMENT INSTRUCTIONS:")
        print(f"   - Build your EXE using PyInstaller")
        print(f"   - Copy the 'browsers' folder to the same directory as openweb.exe")
        print(f"   - Your deployment structure should be:")
        print(f"     └── openweb.exe")
        print(f"     └── browsers/")
        print(f"         └── chromium-<version>/")
        print(f"\n4. The application will automatically detect and use the portable browser")
        print("\n" + "=" * 60)
        return True
    else:
        print("\n✗ Browser directory was not created")
        return False

if __name__ == "__main__":
    success = prepare_portable_browsers()
    sys.exit(0 if success else 1)
