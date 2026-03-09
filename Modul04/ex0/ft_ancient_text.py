print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")

file_name = "ancient_fragment.txt"
print("Accessing Storage Vault:", file_name)

try:
    print("Connection established...\n")
    print("RECOVERED DATA:")
    f = open(file_name, "r")
    print(f.read())
    print("\nData recovery complete. Storage unit disconnected.")
    f.close()
except FileNotFoundError:
    print("ERROR: Storage vault not found. Run data generator first.")
