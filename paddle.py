from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, pos: tuple):
        super().__init__()
        self.pos = pos
        self.create_paddle()

    def create_paddle(self):
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(self.pos)

    #key controls
    def move_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def move_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)