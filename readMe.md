# 🐍 IT Automation Project: Automated Browser Cache Clearing Script

![Status](https://img.shields.io/badge/Status-Completed-success)
![Focus](https://img.shields.io/badge/Focus-Python%20Automation-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%2010-lightgrey)
![Skill](https://img.shields.io/badge/Skill-Scripting-orange)

---

## 📋 Project Objective and Problem Description

**Project Title:** Automated Browser Cache Clearing Script

**Objective:** To automate the repetitive help desk task of clearing browser cache files (specifically Chrome, Edge, and the framework for others) using a Python script, saving time and improving efficiency.

**Problem Description:** Help desk technicians frequently receive user requests to clear browser caches to fix browser-related issues. Performing this task manually is repetitive and time-consuming. This project automates that process with a Python script that deletes cache folders automatically.

---

## 🛠️ Tools and Implementation

**Tools Used:**
* **Python 3**
* **Visual Studio Code**
* **Built-in Python modules:** `os`, `shutil`, `getpass`
* **Environment:** Windows 10

### Implementation Steps

1.  Installed Python on the local system.
2.  Opened Visual Studio Code and created `clear_cache.py`.
3.  Wrote a Python script that identifies cache directories for Chrome and Edge.
4.  Used built-in Python modules (`os`, `shutil`, `getpass`) to find and delete cache folders.
5.  Tested the script by running it from the VS Code terminal.
6.  Verified successful deletion of Chrome cache folders.

### Code Snippet (Sample)

```python
import os, shutil, getpass

user = getpass.getuser()

# Paths target the User's AppData/Local folder, ensuring compatibility across users.
paths = {
 "Chrome": f"C:\\Users\\{user}\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\Cache",
 "Edge": f"C:\\Users\\{user}\\AppData\\Local\\Microsoft\\Edge\\User Data\\Default\\Cache"
 # "Firefox": f"C:\\Users\\{user}\\AppData\\Local\\Mozilla\\Firefox\\Profiles\\...
}

for browser, path in paths.items():
    if os.path.exists(path):
        # shutil.rmtree recursively deletes the directory and all its contents.
        shutil.rmtree(path)
        print(f"Cleared {browser} cache")
    else:
        print(f"{browser} cache not found")