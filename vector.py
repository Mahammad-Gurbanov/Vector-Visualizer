class Vector:
    """
        Represents a 2d vector using its x and y components.
        This class can be used for addition, subtraction, dot product of two
        vectors, and calculating vectors magnitude. An optional color attribute
        may be specified to support visualization.
    """
    def __init__(self, x, y, color=None):
        self.x = x
        self.y = y
        self.color = color if color else "#000000"

    def find_dot_product(self, other):
        x_product = self.x * other.x
        y_product = self.y * other.y
        result = x_product + y_product
        return result

    def find_magnitude(self):
        """ Calculates the magnitude by rounding it to second decimal place."""
        magnitude = (self.x * self.x + self.y * self.y) ** 0.5
        magnitude = round(magnitude, 2)
        return magnitude

    def __add__(self, other):
        res_x = self.x + other.x
        res_y = self.y + other.y
        return Vector(res_x, res_y)

    def __sub__(self, other):
        res_x = self.x - other.x
        res_y = self.y - other.y
        return Vector(res_x, res_y)

    def __repr__(self):
        return f"<{self.x}, {self.y}>"


if __name__ == "__main__":
    v1, v2 = Vector(3, 4), Vector(5, 12)
    print(v1 + v2)
    print(v1 - v2)
    print(v1.find_dot_product(v2), v2.find_dot_product(v1))
    print(v1.find_magnitude(), v2.find_magnitude())
    v3 = Vector(21, 29)
    print(v3.find_dot_product(v1), v3.find_magnitude())