from pathlib import Path
from urllib.parse import quote


def load_env(path):
    """Read KEY=VALUE lines from a .env file into a dict (no extra packages needed)."""
    values = {}
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        values[key.strip()] = value.strip().strip("\"'")
    return values


def build_url(env):
    # 127.0.0.1, not localhost: on Windows "localhost" tries IPv6 first and hangs.
    user = quote(env["POSTGRES_USER"], safe="")
    password = quote(env["POSTGRES_PASSWORD"], safe="")
    host = env.get("HOST", "127.0.0.1")
    port = env.get("PORT", "5432")
    return f"postgresql://{user}:{password}@{host}:{port}/{env['POSTGRES_DB']}"
