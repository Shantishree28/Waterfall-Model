# quadratic_hardcoded.py
from quadratic_common import calculate_roots, validate_coefficients

def main():
    print("=== Quadratic Solver — Hardcoded Variables ===")
    a, b, c = 1, -5, 6   # hardcoded values

    try:
        validate_coefficients(a, b, c)
        x1, x2, D, msg = calculate_roots(a, b, c)
        print(f"Equation: {a}x² + {b}x + {c} = 0")
        print(f"Discriminant (D): {D}")
        print(f"{msg}: {x1}, {x2}")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
