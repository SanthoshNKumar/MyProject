

if __name__ == '__main__':

    print("start")

    import psycopg
    # 127.0.0.1 instead of localhost: on Windows "localhost" tries IPv6 (::1) first, which hangs.
    # psycopg.connect(host="127.0.0.1", port=5432, dbname="calculator", user="calculator", password="calculator")
    URL = "postgresql://calculator:calculator@127.0.0.1:5432/calculator"
    
    with psycopg.connect(URL) as conn:
        for row in conn.execute(
            "SELECT id, operation, a, b, result, created_at FROM calculations ORDER BY id DESC LIMIT 10"
        ):
            print(row)

    print("end")