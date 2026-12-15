
import psycopg
import sys

if __name__ == '__main__':

    print("start")

    URL = "postgresql://calculator:calculator@127.0.0.1:5432/calculator"
    with psycopg.connect(URL, connect_timeout=5) as conn:
        if "--clear" in sys.argv:
            conn.execute("TRUNCATE calculations RESTART IDENTITY")

        for row in conn.execute(
            "SELECT id, operation, a, b, result, created_at FROM calculations ORDER BY id DESC LIMIT 10"
        ):
            print(row)
    
    print("end")