import turtle


class FractalTreeDrawer:
    def __init__(self, recursion_level):
        self.recursion_level = recursion_level
        self.screen = turtle.Screen()
        self.screen.title("Фрактальне дерево")
        self.screen.bgcolor("white")
        
        self.t = turtle.Turtle()
        self.t.speed(0)
        self.t.color("brown")
        self.t.hideturtle()
        self.t.left(90)  # Початковий напрямок вгору

    def draw(self):
        self.t.penup()
        self.t.goto(-50, -250)
        self.t.pendown()
        self._draw_recursive(100, self.recursion_level)
        self.screen.mainloop()

    def _draw_recursive(self, branch_length, level):
        if level == 0:
            return

        self.t.forward(branch_length)
        new_length = branch_length * 0.7

        self.t.left(45)
        self._draw_recursive(new_length, level - 1)

        self.t.right(90)
        self._draw_recursive(new_length, level - 1)

        self.t.left(45)
        self.t.backward(branch_length)


def main():
    try:
        recursion_level = int(input("Введіть рівень рекурсії (наприклад, 8): "))
        if recursion_level < 0:
            print("Рівень рекурсії не може бути від'ємним.")
            return
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    tree_drawer = FractalTreeDrawer(recursion_level)
    tree_drawer.draw()

if __name__ == "__main__":
    main()