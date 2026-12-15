"""Simple calculator supporting addition, subtraction and multiplication."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
}


def calculate(a: float, op: str, b: float) -> float:
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operation '{op}'. Use one of: {', '.join(OPERATIONS)}")
    return OPERATIONS[op](a, b)


def main() -> None:
    print("Calculator (+, -, *). Type 'q' to quit.")
    while True:
        try:
            raw = input("Enter expression (e.g. 3 + 4): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                break
            a, op, b = raw.split()
            print("=", calculate(float(a), op, float(b)))
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
