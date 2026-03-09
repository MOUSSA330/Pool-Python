import sys

print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")


id_test = input("\nInput Stream active. Enter archivist ID: ")
status = input("Input Stream active. Enter status report: ")
print()

print(f"[STANDARD] Archive status from {id_test}: {status}\n")
print("{[}ALERT{]} System diagnostic: Communication channels "
      "verified\n", file=sys.stderr)
print("{[}STANDARD{]} Data transmission complete\n\n")


print("Three-channel communication test successful.")
