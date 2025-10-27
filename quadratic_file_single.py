# quadratic_file_single.py
from quadratic_common import calculate_roots, validate_coefficients

def main():
    print("=== Quadratic Solver — File Input (Single Set) ===")
    fname = "input_single.txt"
    try:
        with open(fname, "r") as file:
            a, b, c = map(float, file.readline().split())
        validate_coefficients(a, b, c)
        x1, x2, D, msg = calculate_roots(a, b, c)
        print(f"Read from file: {fname}")
        print(f"Equation: {a}x² + {b}x + {c} = 0")
        print(f"Discriminant (D): {D}")
        print(f"{msg}: {x1}, {x2}")
    except FileNotFoundError:
        print("File not found.")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
