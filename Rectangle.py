class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        """Обчислює площу прямокутника"""
        return self.width * self.height

    def calculate_perimeter(self):
        """Обчислює периметр прямокутника"""
        return 2 * (self.width + self.height)


# Приклад використання:
rectangle = Rectangle(5, 10)

print("Ширина:", rectangle.width)
print("Висота:", rectangle.height)
print("Площа:", rectangle.calculate_area())
print("Периметр:", rectangle.calculate_perimeter())

