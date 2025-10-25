import os
import shutil
import getpass

# Get current user name
user = getpass.getuser()

# Define cache paths
paths = {
    "Chrome": f"C:\\Users\\{user}\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\Cache",
    "Edge": f"C:\\Users\\{user}\\AppData\\Local\\Microsoft\\Edge\\User Data\\Default\\Cache",
    "Firefox": f"C:\\Users\\{user}\\AppData\\Local\\Mozilla\\Firefox\\Profiles"
}

def clear_cache(path):
    if os.path.exists(path):
        try:
            shutil.rmtree(path)
            print(f"[✓] Cleared cache: {path}")
        except Exception as e:
            print(f"[!] Could not clear {path}: {e}")
    else:
        print(f"[i] Path not found: {path}")

print("=== Clearing browser caches ===")
for browser, path in paths.items():
    if browser == "Firefox":
        if os.path.exists(path):
            for folder in os.listdir(path):
                if "default-release" in folder:
                    clear_cache(os.path.join(path, folder, "cache2"))
    else:
        clear_cache(path)

print("=== Cache clearing complete! ===")