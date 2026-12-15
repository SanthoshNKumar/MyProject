
import sys
from pathlib import Path

import psycopg

from util import build_url, load_env

if __name__ == '__main__':

    print("start")

    URL = build_url(load_env(Path(__file__).resolve().parent.parent / "Infra" / ".env"))
    with psycopg.connect(URL, connect_timeout=5) as conn:
        if "--clear" in sys.argv:
            conn.execute("TRUNCATE calculations RESTART IDENTITY")

        for row in conn.execute(
            "SELECT id, operation, a, b, result, created_at FROM calculations ORDER BY id DESC LIMIT 10"
        ):
            print(row)
    
    print("end")