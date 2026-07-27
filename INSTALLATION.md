# 🚀 OpenWebFramework Installation Guide

Welcome to the OpenWebFramework installation guide! This document will walk you through the complete setup process to get your testing framework up and running.

## 📋 Prerequisites

Before starting the installation, ensure you have the following:

- **Python 3.11.9** (Required version)
- **Windows OS** (This guide is optimized for Windows)
- **Administrative privileges** (for some installations)
- **Internet connection** (for downloading packages)

## 🐍 Python 3.11.9 Installation

### Step 1: Download Python 3.11.9

1. Visit the official Python website: [https://www.python.org/downloads/release/python-3119/](https://www.python.org/downloads/release/python-3119/)
2. Download the **Windows installer (64-bit)** or **Windows installer (32-bit)** based on your system
3. Run the installer as Administrator

### Step 2: Configure Python Installation

During installation, make sure to:
- ✅ Check "Add Python 3.11 to PATH"
- ✅ Check "Install for all users" (if prompted)
- ✅ Choose "Customize installation"
- ✅ Select all optional features
- ✅ Check "Add Python to environment variables"

### Step 3: Verify Python Installation

Open Command Prompt and run:
```cmd
python --version
```
Expected output: `Python 3.11.9`

## 📦 Project Setup

### Step 1: Clone/Download the Project

Navigate to your desired directory and ensure you have the OpenWebFramework project files.

### Step 2: Create Virtual Environment

```cmd
cd c:\DEV\openwebframework
python -m venv venv
```

### Step 3: Activate Virtual Environment

```cmd
venv\Scripts\activate
```

You should see `(venv)` at the beginning of your command prompt.

## 📚 Install Required Packages

**⚠️ Important Note:** This framework is designed to work with specific package versions as listed in requirements.txt. Do not upgrade packages unless specifically instructed, as newer versions may cause compatibility issues.

### Step 1: Upgrade pip

```cmd
python -m pip install --upgrade pip
```

### Step 2: Install Requirements

Install all required packages using the requirements.txt file:

```cmd
pip install -r requirements.txt
```

### Step 3: Install Additional Required Packages

Some packages may not be included in requirements.txt or might be commented out. Install these manually with the exact versions used in the project:

```cmd
pip install pyodbc==4.0.32
pip install pdfquery==0.4.3
pip install PyPDF4==1.27.0
```

**Important:** Use the exact versions specified above to ensure compatibility with the framework.

### Step 4: Update pip (Optional but Recommended)

```cmd
python -m pip install --upgrade pip
```

This will install all the necessary packages including:
- 🎭 **Playwright** - Web automation framework
- 🐼 **Pandas** - Data manipulation and analysis
- 📊 **OpenPyXL** - Excel file handling
- 🔍 **BeautifulSoup4** - HTML/XML parsing
- 📝 **Jupyter** - Interactive notebooks
- 🛡️ **Cryptography** - Security and encryption
- 🗄️ **PyODBC** - Database connectivity
- 📄 **PDFQuery** - PDF data extraction
- 📋 **PyPDF4** - PDF file processing
- And many more essential packages...

## 🌐 Environment Configuration

After successful package installation, configure the environment variables:

### Step 1: Set Node TLS Configuration

```cmd
set NODE_TLS_REJECT_UNAUTHORIZED=0
```

### Step 2: Set Playwright Browsers Path

```cmd
set PLAYWRIGHT_BROWSERS_PATH=0
```

### Step 3: Make Environment Variables Permanent (Optional)

To make these environment variables permanent:

1. Press `Win + R`, type `sysdm.cpl`, and press Enter
2. Click on "Environment Variables"
3. Under "User variables" or "System variables", click "New"
4. Add the following variables:
   - Variable name: `NODE_TLS_REJECT_UNAUTHORIZED`, Value: `0`
   - Variable name: `PLAYWRIGHT_BROWSERS_PATH`, Value: `0`

## 🎭 Playwright Browser Installation

### Install Playwright Browsers

Run the following command to install the required browsers:

```cmd
playwright install
```

Or install specific browsers:

```cmd
playwright install chromium
playwright install firefox
playwright install webkit
```

This will download and install:
- Chromium
- Firefox  
- WebKit (Safari engine)
- FFMPEG (for video recording)

### Install Playwright System Dependencies

```cmd
playwright install-deps
```

## ✅ Verification & Testing

### Step 1: Verify Installation

Create a simple test file to verify everything is working:

```cmd
python -c "import playwright; import pandas; import openpyxl; import pyodbc; import pdfquery; print('✅ All packages installed successfully!')"
```

### Step 2: Test Playwright

```cmd
python -c "from playwright.sync_api import sync_playwright; print('✅ Playwright is ready!')"
```

### Step 3: Test Database Connectivity

```cmd
python -c "import pyodbc; print('✅ Database connectivity ready!')"
```

### Step 4: Run Main Application

```cmd
python main.py
```

**Expected Output:** The application should start successfully and show logging information like:
```
2025-07-17 16:17:17,783 | INFO | Checking 'excel.exe' application
2025-07-17 16:17:17,864 | INFO | Reading TestConfig Files
...
```

## 🚨 Troubleshooting

### Common Issues and Solutions

#### Issue: "ModuleNotFoundError: No module named 

Install the missing package with exact version:
```cmd

pip install pyodbc==4.0.32
pip install pdfquery==0.4.3
pip install PyPDF4==1.27.0

```

#### Issue: "Python is not recognized"
**Solution:** Ensure Python is added to PATH during installation or add it manually.

#### Issue: "pip is not recognized"
**Solution:** Reinstall Python with "Add to PATH" option checked.

#### Issue: "Permission denied" during installation
**Solution:** Run Command Prompt as Administrator.

#### Issue: Playwright browser download fails
**Solution:** 
```cmd
set PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=0
playwright install --force
```

#### Issue: SSL Certificate errors
**Solution:** The `NODE_TLS_REJECT_UNAUTHORIZED=0` setting should resolve this.

**Note:** You may see a warning message like:
```
(node:32604) Warning: Setting the NODE_TLS_REJECT_UNAUTHORIZED environment variable to '0' makes TLS connections and HTTPS requests insecure by disabling certificate verification.
```
This is expected and safe for testing environments.

#### Issue: "A new release of pip is available"
**Solution:** Update pip to the latest version:
```cmd
python -m pip install --upgrade pip
```

#### Issue: PyInstaller build fails
**Solution:** Make sure all dependencies are installed and try:
```cmd
pip install pyinstaller==5.6.2
PyInstaller --clean --noconfirm --onefile --console --icon "C:\DEV\openwebframework\ramco.ico" "C:\DEV\openwebframework\main.py"
```

#### Issue: Executable won't run on other machines
**Solution:** Ensure the target machine has the same architecture (32-bit/64-bit) and Windows version compatibility.

## 📁 Project Structure

After successful installation, your project structure should look like:

```
openwebframework/
├── venv/                     # Virtual environment (or venv3.11/)
├── requirements.txt          # Package dependencies
├── main.py                  # Main application entry point
├── configuration.py         # Configuration settings
├── page_action.py          # Page action handlers
├── navigation.py           # Navigation utilities
├── steps.py                # Test step definitions
├── db_query.py             # Database query handlers
├── Drivers/                # WebDriver files
├── Output/                 # Test results and reports
├── Logger/                 # Log files
├── ParallelExecution/      # Parallel execution modules
├── pdf_extractor/          # PDF processing modules
├── tmp/                    # Temporary files
└── ...                     # Other project files
```

## �️ Creating Standalone Executable (Optional)

If you want to create a standalone executable file that can run without Python installation:

### Step 1: Install PyInstaller

PyInstaller should already be installed from requirements.txt, but if needed:

```cmd
pip install pyinstaller==5.6.2
```

### Step 2: Create Executable

Run the following command to create a standalone executable:

```cmd
PyInstaller --noconfirm --onefile --console --icon "C:\DEV\openwebframework\ramco.ico" "C:\DEV\openwebframework\main.py"
```

This command will:
- `--noconfirm`: Overwrite existing files without asking
- `--onefile`: Create a single executable file
- `--console`: Show console window (for logging output)
- `--icon`: Use the Ramco icon for the executable
- Target the main.py file

### Step 3: Locate Executable

After successful build, the executable will be located at:
```
C:\DEV\openwebframework\dist\main.exe
```

### Step 4: Run Executable

You can now run the application without Python:
```cmd
cd C:\DEV\openwebframework\dist
main.exe
```

**Note:** The executable will be larger (around 100-200MB) as it includes the Python interpreter and all dependencies.

## �🎯 Next Steps

1. **Configure your test settings** in `configuration.py`
2. **Review the main application** in `main.py`
3. **Check the sample test cases** in the project
4. **Set up your test data** in Excel files
5. **Configure database connections** if using database features
6. **Start building your test automation scripts**
7. **Create executable** for distribution (optional)

## 🎉 Success Indicators

Your installation is successful when:
- ✅ Python 3.11.9 is installed and accessible
- ✅ All required packages are installed without errors
- ✅ Environment variables are set correctly
- ✅ Playwright browsers are downloaded successfully
- ✅ `python main.py` runs without ModuleNotFoundError
- ✅ Application logs show "Reading TestConfig Files" and other startup messages
- ✅ (Optional) Executable created successfully with PyInstaller

## 📋 Distribution Options

### Option 1: Python Environment
- Users need Python 3.11.9 and all dependencies installed
- Follow this installation guide completely
- Run with: `python main.py`

### Option 2: Standalone Executable
- No Python installation required on target machines
- Larger file size but easier distribution
- Run with: `main.exe`

## 📞 Support

If you encounter any issues during installation:

1. Check the troubleshooting section above
2. Verify all prerequisites are met
3. Ensure you're using Python 3.11.9 specifically
4. Make sure all environment variables are set correctly

## 📜 License

This project follows the licensing terms specified in the project repository.

---

**🎉 Congratulations!** Your OpenWebFramework is now ready for test automation! Happy testing! 🚀

---

--- Requirements.txt----

# python v3.11.9
altgraph==0.17.2
anyio==3.6.2
argon2-cffi==21.3.0
argon2-cffi-bindings==21.2.0
asttokens==2.0.5
atlassian-python-api==3.41.19 #3.31.0
attrs==22.1.0
# auto-py-to-exe==2.24.0
backcall==0.2.0
bcrypt==4.0.1
beautifulsoup4==4.11.1
bleach==5.0.1
# bottle==0.12.21
# bottle-websocket==0.2.9
Brotli==1.0.9
cachetools==5.2.0
certifi==2022.6.15
cffi==1.15.1
chardet==5.1.0
charset-normalizer==2.1.0
click==8.1.3
colorama==0.4.6
commonmark==0.9.1
comtypes==1.1.14
configobj==5.0.8 #5.0.6
cryptography==38.0.3
cssselect==1.2.0
debugpy==1.6.3
decorator==5.1.1
defusedxml==0.7.1
Deprecated==1.2.13
distlib==0.3.6
distro==1.7.0
# Eel==0.14.0
entrypoints==0.4
et-xmlfile==1.1.0
executing==0.9.0
fastjsonschema==2.16.2
frozenlist==1.3.3 #1.3.0
future==1.0.0 #0.18.2
# gevent==21.12.0
# gevent-websocket==0.10.1
# greenlet==1.1.2
h11==0.13.0
idna==3.3
importlib-metadata==4.13.0
ipykernel==6.17.1
ipython==8.7.0
ipython-genutils==0.2.0
jedi==0.18.1
Jinja2==3.1.2
jproperties==2.1.1
jsonschema==4.17.3
jupyter-server==1.23.4
jupyter_client==7.4.8
jupyter_core==5.1.2
jupyterlab-pygments==0.2.2
keyboard==0.13.5
lxml==4.9.2
MarkupSafe==2.1.2 #2.1.1
matplotlib-inline==0.1.6
mistune==0.8.4
mock==4.0.3
msal==1.18.0
msgpack==1.0.5 #1.0.4
multidict==6.0.3 #6.0.2
nanoid==2.0.0
natsort==8.2.0
nbclassic==0.4.8
nbclient==0.7.2
nbconvert==6.5.4
nbformat==5.7.1
nest-asyncio==1.5.5
notebook==6.5.2
notebook_shim==0.2.2
numpy==1.23.2 #1.23.1
oauthlib==3.2.0
opencv-python==4.6.0.66
openpyxl==3.0.10
packaging==21.3
pandas==1.5.0 #1.3.4
pandocfilters==1.5.0
paramiko==3.5.1
parso==0.8.3
############# pdfminer==20191125 @@
pdfminer.six==20221105
pdfplumber==0.9.0
############# pdfquery==0.4.3 @@
pefile==2023.2.7 #2022.5.30
pickleshare==0.7.5
Pillow==9.2.0
platformdirs==2.5.4
playwright==1.49.0 #1.23.0
ply==3.11
prometheus-client==0.15.0
prompt-toolkit==3.0.32
protobuf==3.20.1
psutil==5.9.4 #5.9.1
pure-eval==0.2.2
pyarrow==10.0.1 #8.0.0
pycparser==2.21
pycryptodome==3.15.0
pyee==12.0.0 #8.1.0
Pygments==2.12.0
pyinstaller==5.6.2
pyinstaller-hooks-contrib==2022.13
PyJWT==2.6.0
pymssql==2.2.6 #2.2.5
PyNaCl==1.5.0
############# pyodbc==4.0.32 @@
pypandoc==1.14
pyparsing==3.0.9
PyPDF2==3.0.1
############# PyPDF4==1.27.0 @@
############# pyperclip==1.8.2 @@
pypiwin32==223
pyquery==2.0.0
# pyrsistent==0.18.1
pyspnego==0.11.2
python-dateutil==2.8.2
python-docx==1.1.2
python-dotenv==0.20.0
# pytweening==1.0.4
pytz==2022.1
pytz-deprecation-shim==0.1.0.post0
pywin32==305
pywin32-ctypes==0.2.0
# pywinpty==2.0.6
# pyzmq==23.2.0
requests==2.28.1
requests-oauthlib==1.3.1
requests-toolbelt==0.9.1
rich==12.6.0
roman==4.0
screeninfo==0.8.1
Send2Trash==1.8.0
shellingham==1.4.0
sip==6.6.2
six==1.16.0
smbprotocol==1.15.0
smmap==5.0.0
sniffio==1.2.0
soupsieve==2.3.2.post1
sspilib==0.2.0
stack-data==0.5.1
terminado==0.15.0
textual==0.3.0
tinycss2==1.2.1
toml==0.10.2
tornado==6.2
tqdm==4.66.5
traitlets==5.3.0
typer==0.6.1
typing_extensions==4.12.2
tzdata==2022.7
urllib3==1.26.10
Wand==0.6.11
wcwidth==0.2.5
webencodings==0.5.1
websocket-client==1.4.2
# websockets==10.1
whichcraft==0.6.1
widgetsnbextension==3.6.1
wrapt==1.14.1
xlrd==2.0.1
XlsxWriter==3.1.1
xlwings==0.28.5
# yarl==1.7.2
# zipp==3.10.0
# zope.event==4.5.0
# zope.interface==5.5.1

*Last updated: July 2025*
