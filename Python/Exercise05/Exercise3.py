import math


def has_even_number(numbers):
    """Return True if numbers contains at least one even integer, else False."""
    for n in numbers:
        if n % 2 == 0:
            return True
    return False


# Test calls so you actually see output
print(has_even_number([1, 3, 5, 8]))  # True
print(has_even_number([1, 3, 5]))     # False
print(has_even_number([]))            # False

# Lambda function for volume of a cylinder
cylinder_volume = lambda radius, height: math.pi * (radius ** 2) * height
print(cylinder_volume(3, 10))         # ~282.7433