import os
from dotenv import load_dotenv


DEFAULTS: dict[str, str] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": "Disconnected",
    "API_KEY": "Denied",
    "LOG_LEVEL": "INFO",
    "ZION_ENDPOINT": "N/A",
}

current_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(current_dir, ".env")
gitignore_path = os.path.join(current_dir, ".gitignore")


def load_config() -> dict[str, str]:
    load_dotenv(env_path)
    settings: dict[str, str] = {}
    for key, default_value in DEFAULTS.items():
        set_value = os.environ.get(key)
        if not set_value:
            print(f"[WARNING] {key} not configured, ", end='')
            print("setting to default values.")
            set_value = default_value
        settings[key] = set_value
    if settings["MATRIX_MODE"] not in ("development", "production"):
        print("[WARNING] MATRIX_MODE invalid, setting to development.")
        settings["MATRIX_MODE"] = "development"
    return settings


def gitignore_check() -> bool:
    try:
        with open(gitignore_path, 'r') as f:
            return ".env" in [line.strip() for line in f]
    except FileNotFoundError:
        return False


print("\nORACLE STATUS: Consulting the configuration...")

config = load_config()
has_key: bool = (config["API_KEY"] != DEFAULTS["API_KEY"])

print()
print('Configuration loaded:')
print(f"Mode: {config['MATRIX_MODE']}")
if config["DATABASE_URL"] != DEFAULTS["DATABASE_URL"]:
    if (config["MATRIX_MODE"] == "development"):
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to production instance")
else:
    print("Database: Disconnected")
if has_key:
    print("API Access: Authenticated")
else:
    print("API Access: Denied")
print(f"Log Level: {config['LOG_LEVEL']}")
if config["ZION_ENDPOINT"] != DEFAULTS["ZION_ENDPOINT"]:
    print("Remote Network: Online")
else:
    print("Remote Network: Offline")

print("\nConfiguration security check:")
with open(__file__, "r") as f:
    file = f.read()
if (has_key and config['API_KEY'] in file):
    print("[WARNING] API key found in source code")
else:
    print("[OK] No hardcoded secrets detected")
if gitignore_check() is True:
    print("[OK] .env file properly ignored by git")
else:
    print("[WARNING] .env file is not ignored by git")
print("[OK] Production overrides available")
print("\nThe Oracle sees all configurations.")
