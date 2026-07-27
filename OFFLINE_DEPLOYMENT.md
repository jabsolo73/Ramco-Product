# Offline Deployment Guide for OpenWeb Framework

## Overview
This guide explains how to deploy the OpenWeb Framework EXE in offline/air-gapped environments where internet access is not available.

## Deployment Package Structure

Your deployment should include:
```
deployment/
├── openweb.exe              (112 MB - Your main application)
└── browsers/                 (~300 MB - Portable Chromium browser)
    └── chromium-<version>/
        ├── chrome-win/
        └── ...
```

## Setup Instructions

### 1. Build the EXE (One-time on build machine with internet)

```cmd
.venv\Scripts\python -m PyInstaller --noconfirm --onefile --console --icon "D:\Dev\OpenWeb_Swiftest\openwebframework\ramco.ico" "D:\Dev\OpenWeb_Swiftest\openwebframework\main.py"
```

### 2. Prepare Portable Browsers (One-time on build machine with internet)

```cmd
.venv\Scripts\python prepare_portable_browsers.py
```

This creates a `browsers/` folder (~300MB) in your project directory.

### 3. Package for Deployment

Create your deployment package:
1. Copy `dist\openweb.exe` to a deployment folder
2. Copy the entire `browsers\` folder next to the EXE
3. Zip/compress the deployment folder

**Final deployment package size:** ~400-450 MB

### 4. Deploy to Target Machine (Offline)

On the target machine:
1. Extract the deployment package to any location (e.g., `C:\OpenWeb\`)
2. Ensure the structure is:
   ```
   C:\OpenWeb\
   ├── openweb.exe
   └── browsers\
   ```
3. Run `openweb.exe`

The application will automatically detect and use the portable browser - no internet required!

## Troubleshooting

### "Portable browser not found" error
- Verify the `browsers` folder is in the same directory as `openweb.exe`
- Check that the folder contains `chromium-<version>\chrome-win\chrome.exe`

### Browser version mismatch
- Re-run `prepare_portable_browsers.py` to get the latest compatible browser version
- Ensure you're using the same Python/Playwright version for building and browser preparation

## Notes

- The portable browser is ~300MB but only needs to be deployed once
- Updates to your application (openweb.exe) don't require re-deploying the browser
- Browser updates require running `prepare_portable_browsers.py` again on a machine with internet
