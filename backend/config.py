from pathlib import Path
import os


PROJECT_ROOT = Path(__file__).resolve().parent.parent

ANDROID_LOCAL_PROPERTIES = (
        PROJECT_ROOT / "local.properties"
)


def read_local_properties() -> dict:

    values = {}

    if not ANDROID_LOCAL_PROPERTIES.exists():
        return values

    content = ANDROID_LOCAL_PROPERTIES.read_text(
        encoding="utf-8",
        errors="ignore"
    )

    for raw_line in content.splitlines():

        line = raw_line.strip()

        if not line:
            continue

        if line.startswith("#"):
            continue

        if "=" not in line:
            continue

        key, value = line.split("=", 1)

        values[key.strip()] = value.strip()

    return values


def get_groq_api_key() -> str:

    environment_key = os.getenv(
        "GROQ_API_KEY"
    )

    if environment_key:
        return environment_key.strip()

    local_properties = (
        read_local_properties()
    )

    local_key = local_properties.get(
        "GROQ_API_KEY"
    )

    if local_key:
        return local_key.strip()

    raise RuntimeError(
        "GROQ_API_KEY not found.\n"
        "Add GROQ_API_KEY=gsk_... "
        "to local.properties "
        "or set the environment variable."
    )


GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.1-8b-instant"
)

FLASK_HOST = os.getenv(
    "FLASK_HOST",
    "0.0.0.0"
)

FLASK_PORT = int(
    os.getenv(
        "FLASK_PORT",
        "5000"
    )
)