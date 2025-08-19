from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.move_speed = .1
        self.distance_x = 10
        self.distance_y = 10

    def move(self):
        """Move the ball 10 pixels away from its origin."""
        x_pos = self.xcor() + self.distance_x
        y_pos = self.ycor() + self.distance_y
        self.goto(x_pos, y_pos)

    def wall_bounce(self):
        """Flips Y direction when ball hits top/bottom wall."""
        self.distance_y *= -1

    def paddle_bounce(self):
        """Flips X direction and add speed when ball hit the right/left paddle."""
        self.distance_x *= -1
        self.move_speed *= 0.9

    def reset_location(self):
        """Recenter ball and restart motion after scoring."""
        self.goto(0,0)
        self.move_speed = .1
        self.paddle_bounce()

