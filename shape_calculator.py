import geometry_utils as gu

def main():
    shape = input("Enter shape (circle, rectangle, triangle): ").lower()
    operation = input("Enter operation (area, perimeter): ").lower()

    try:
        if shape == "circle":
            r = float(input("Enter radius: "))
            if operation == "area":
                result = gu.circle_area(r)
            elif operation == "perimeter":
                result = gu.circle_perimeter(r)

        elif shape == "rectangle":
            w = float(input("Enter width: "))
            h = float(input("Enter height: "))
            if operation == "area":
                result = gu.rectangle_area(w, h)
            elif operation == "perimeter":
                result = gu.rectangle_perimeter(w, h)

        elif shape == "triangle":
            b = float(input("Enter base: "))
            h = float(input("Enter height: "))
            if operation == "area":
                result = gu.triangle_area(b, h)
            else:
                raise ValueError("Triangle only supports area.")

        else:
            raise ValueError("Invalid shape.")

        print("Result:", round(result, 2))

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()