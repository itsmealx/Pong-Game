from turtle import Turtle

class Line(Turtle):
    """Add dashed line at the center."""
    def __init__(self):
        super().__init__()
        self.goto(0, 300)
        self.setheading(270)
        self.pensize(2)
        self.color("white")
        self.hideturtle()
        self.draw_line()

    def draw_line(self):
        for i in range(0, 301):
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)