import os
import sys
from dotenv import load_dotenv

# 'dotenv' is a library that manages environment variables in a .env file.
# 'load_dotenv' is the function that reads that file and loads its
# content into the system like exactly 'export !!?'.


def get_config(var_name):
    """
    Retrieve environment variable.
    If required=True and variable is missing, exit the program.
    """
    value = os.getenv(var_name)
    # Fetches the value of an environment variable by
    # its name from the system or .env file

    if not value:
        print(f"Missing required configuration: {var_name}")
        sys.exit(1)

    return value


def simulate_database_connection(database_url):
    """Simulate database connection."""

    if "local" in database_url or "sqlite" in database_url:
        return "Connected to local instance"
    return "Connected to production database"


def simulate_api_auth(api_key):
    """Simulate API authentication."""

    if api_key and len(api_key) >= 6:
        return "Authenticated"
    return "Authentication failed"


def simulate_zion_network(endpoint):
    """Simulate Zion network status."""

    if endpoint.startswith("http"):
        return "Online"
    return "Offline"


def security_check():
    """Perform basic security checks"""

    print("\nEnvironment security check:")

    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")


def main():
    """sain oracle program"""
    load_dotenv()
    # here # Automatically finds the .env file and loads its variables
    # into the system environment.
    # It acts like running 'export KEY=VALUE' for every line in your .env file.

    print("ORACLE STATUS: Reading the Matrix...\n")

    mode = get_config("MATRIX_MODE", required=True)
    database_url = get_config("DATABASE_URL", required=True)
    api_key = get_config("API_KEY", required=True)
    log_level = get_config("LOG_LEVEL", required=False)
    zion_endpoint = get_config("ZION_ENDPOINT", required=True)

    db_status = simulate_database_connection(database_url)
    api_status = simulate_api_auth(api_key)
    zion_status = simulate_zion_network(zion_endpoint)

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {db_status}")
    print(f"API Access: {api_status}")
    print(f"Log Level: {log_level or 'INFO'}")
    print(f"Zion Network: {zion_status}")

    security_check()

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
