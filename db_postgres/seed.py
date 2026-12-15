"""Insert sample calculations, then print the latest rows.

Usage:  py seed.py            (adds 8 sample rows)
        py seed.py --clear    (deletes ALL rows in calculations first)
"""

import sys

import psycopg

# 127.0.0.1, not localhost: on Windows "localhost" tries IPv6 first and hangs.
URL = "postgresql://calculator:calculator@127.0.0.1:5432/calculator"

SAMPLES = [
    ("add", 2, 3),
    ("add", 2.5, 4),
    ("subtract", 10, 4),
    ("subtract", 3, 8),
    ("multiply", 6, 7),
    ("multiply", 1.5, 4),
    ("+", 100, 250.5),
    ("*", 12, 12),
]

OPS = {
    "add": lambda a, b: a + b, "+": lambda a, b: a + b,
    "subtract": lambda a, b: a - b, "-": lambda a, b: a - b,
    "multiply": lambda a, b: a * b, "*": lambda a, b: a * b,
}

if __name__ == "__main__":
    with psycopg.connect(URL, connect_timeout=5) as conn:
        if "--clear" in sys.argv:
            conn.execute("TRUNCATE calculations RESTART IDENTITY")
            print("cleared calculations")

        for op, a, b in SAMPLES:
            conn.execute(
                "INSERT INTO calculations (operation, a, b, result) VALUES (%s, %s, %s, %s)",
                (op, a, b, OPS[op](a, b)),
            )
        print(f"inserted {len(SAMPLES)} sample rows\n")

        for row in conn.execute(
            "SELECT id, operation, a, b, result, created_at FROM calculations ORDER BY id DESC LIMIT 10"
        ):
            print(row)
