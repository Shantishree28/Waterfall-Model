# quadratic_keyboard.py
from quadratic_common import calculate_roots, validate_coefficients

def main():
    print("=== Quadratic Solver — Keyboard Input ===")
    try:
        a = float(input("Enter coefficient a: "))
        b = float(input("Enter coefficient b: "))
        c = float(input("Enter coefficient c: "))
        validate_coefficients(a, b, c)
        x1, x2, D, msg = calculate_roots(a, b, c)
        print(f"\nEquation: {a}x² + {b}x + {c} = 0")
        print(f"Discriminant (D): {D}")
        print(f"{msg}: {x1}, {x2}")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
