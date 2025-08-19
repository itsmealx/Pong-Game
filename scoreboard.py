from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial", 30, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score = 0
        self.r_score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        """Update the scores of players."""
        self.clear()
        self.goto(-100, 250)
        self.write(f"{self.l_score}", align=ALIGNMENT, font=FONT)
        self.goto(100, 250)
        self.write(f"{self.r_score}", align=ALIGNMENT, font=FONT)

    #add one point to each player if it misses to hit the ball
    def add_l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def add_r_point(self):
        self.r_score += 1
        self.update_scoreboard()
