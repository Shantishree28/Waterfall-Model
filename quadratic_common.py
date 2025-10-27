# quadratic_common.py
import math

def validate_coefficients(a: float, b: float, c: float):
    """Ensure coefficient a is not zero."""
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero. Not a quadratic equation.")
    return True

def calculate_roots(a: float, b: float, c: float):
    """Calculate the roots and discriminant of a quadratic equation."""
    D = b**2 - 4*a*c
    if D > 0:
        sqrt_D = math.sqrt(D)
        x1 = (-b + sqrt_D) / (2*a)
        x2 = (-b - sqrt_D) / (2*a)
        return (x1, x2, D, "Two real roots")
    elif D == 0:
        x = -b / (2*a)
        return (x, x, D, "One real root")
    else:
        sqrt_D = math.sqrt(abs(D))
        real = -b / (2*a)
        imag = sqrt_D / (2*a)
        x1 = complex(real, imag)
        x2 = complex(real, -imag)
        return (x1, x2, D, "Two complex roots")
