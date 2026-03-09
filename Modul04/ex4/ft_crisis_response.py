print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

try:
    print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")
    with open("lost_archive.txt", "r") as f:
        content = f.read()
        print(f"SUCCESS: Archive recovered - ``{content}''")
        print("STATUS: Normal operations resumed")
except FileNotFoundError:
    print("RESPONSE: Archive not found in storage matrix")
    print("STATUS: Crisis handled, system stable")

try:
    print("\nCRISIS ALERT: Attempting access to 'classified_vault.txt'...")
    with open("classified_vault.txt", "r") as f:
        f.read()
except PermissionError:
    print("RESPONSE: Security protocols deny access")
    print("STATUS: Crisis handled, security maintained\n")

try:
    print("ROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")
    with open("standard_archive.txt", "r") as f:
        content = f.read()
        print(f"SUCCESS: Archive recovered - ``{content}''")
        print("STATUS: Normal operations resumed")
except Exception:
    pass

print("\nAll crisis scenarios handled successfully. Archives secure.")
