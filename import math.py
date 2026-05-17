import math


class Shape:
    def __init__(self, name, color, x, y):
        self.name = name
        self.color = color
        self.x = x
        self.y = y

    def calculate_area(self):
        return 0

    def calculate_perimeter(self):
        return 0

    def display_info(self):
        print("Назва фігури:", self.name)
        print("Колір:", self.color)
        print("Координати центру:", self.x, self.y)
        print("Площа:", round(self.calculate_area(), 2))
        print("Периметр:", round(self.calculate_perimeter(), 2))


class Circle(Shape):
    def __init__(self, color, x, y, radius):
        super().__init__("Circle", color, x, y)
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2

    def calculate_perimeter(self):
        return 2 * math.pi * self.radius

    def display_info(self):
        super().display_info()
        print("Радіус:", self.radius)


class Rectangle(Shape):
    def __init__(self, color, x, y, width, height):
        super().__init__("Rectangle", color, x, y)
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

    def calculate_perimeter(self):
        return 2 * (self.width + self.height)

    def display_info(self):
        super().display_info()
        print("Ширина:", self.width)
        print("Висота:", self.height)


class Square(Rectangle):
    def __init__(self, color, x, y, side):
        super().__init__(color, x, y, side, side)
        self.name = "Square"
        self.side = side

    def display_info(self):
        Shape.display_info(self)
        print("Сторона:", self.side)


class Triangle(Shape):
    def __init__(self, color, x, y, side_a, side_b, side_c):
        super().__init__("Triangle", color, x, y)
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c

    def calculate_area(self):
        p = self.calculate_perimeter() / 2
        return math.sqrt(p * (p - self.side_a) * (p - self.side_b) * (p - self.side_c))

    def calculate_perimeter(self):
        return self.side_a + self.side_b + self.side_c

    def display_info(self):
        super().display_info()
        print("Сторона A:", self.side_a)
        print("Сторона B:", self.side_b)
        print("Сторона C:", self.side_c)


shapes = [
    Circle("Red", 0, 0, 5),
    Rectangle("Blue", 2, 3, 4, 6),
    Square("Green", 1, 1, 4),
    Triangle("Yellow", 3, 2, 3, 4, 5)
]

for shape in shapes:
    shape.display_info()
    print()