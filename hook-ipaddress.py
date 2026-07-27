"""
PyInstaller hook for ipaddress module.
Forces stdlib ipaddress into the bundle to fix bootstrap failures.
"""
from PyInstaller.utils.hooks import get_module_file_attribute

binaries = []
datas = []
hiddenimports = ['ipaddress']
