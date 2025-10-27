# quadratic_file_multiple.py
from quadratic_common import calculate_roots, validate_coefficients

def main():
    print("=== Quadratic Solver — File Input (Multiple Sets) ===")
    fname = "input_multiple.txt"
    try:
        with open(fname, "r") as file:
            for i, line in enumerate(file, 1):
                try:
                    a, b, c = map(float, line.split())
                    validate_coefficients(a, b, c)
                    x1, x2, D, msg = calculate_roots(a, b, c)
                    print(f"\nSet {i}: {a}x² + {b}x + {c} = 0")
                    print(f"  Discriminant (D): {D}")
                    print(f"  {msg}: {x1}, {x2}")
                except ValueError as e:
                    print(f"Error in line {i}: {e}")
    except FileNotFoundError:
        print("File not found.")

if __name__ == "__main__":
    main()
