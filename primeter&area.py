import math


def rectangle(length: float, width: float) -> tuple[float, float]:
    perimeter = 2 * (length + width)
    area = length * width
    return perimeter, area


def square(side: float) -> tuple[float, float]:
    perimeter = 4 * side
    area = side * side
    return perimeter, area


def circle(radius: float) -> tuple[float, float]:
    perimeter = 2 * math.pi * radius  # Circumference
    area = math.pi * (radius ** 2)
    return perimeter, area


def triangle(a: float, b: float, c: float) -> tuple[float, float]:
    # Perimeter is the sum of all three sides
    perimeter = a + b + c
    # Area using Heron's formula
    s = perimeter / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return perimeter, area


def main() -> None:
    print("Choose a shape:")
    print("1. Rectangle\n2. Square\n3. Circle\n4. Triangle")
    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        p, a = rectangle(length, width)
    elif choice == "2":
        side = float(input("Enter side length: "))
        p, a = square(side)
    elif choice == "3":
        radius = float(input("Enter radius: "))
        p, a = circle(radius)
    elif choice == "4":
        a_side = float(input("Enter side A: "))
        b_side = float(input("Enter side B: "))
        c_side = float(input("Enter side C: "))
        if (
            a_side + b_side <= c_side
            or a_side + c_side <= b_side
            or b_side + c_side <= a_side
        ):
            print("Invalid triangle sides (sum of any two sides must exceed the third).")
            return
        p, a = triangle(a_side, b_side, c_side)
    else:
        print("Invalid choice.")
        return

    print(f"Perimeter: {p:.2f}")
    print(f"Area: {a:.2f}")


if __name__ == "__main__":
    main()