import time
from turtle import Screen
from line import Line
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen = Screen()

#screen SETUP
screen.setup(height=600, width=800)
screen.cv._rootwindow.resizable(False, False) #prevents screen resizing
screen.title("Pong Game")
screen.bgcolor("black")
screen.tracer(0)
screen.listen()

#constructin right and left paddle objects
r_paddle = Paddle(pos=(350, 0))
l_paddle = Paddle(pos=(-350, 0))

#objects construction
ball = Ball()
scoreboard = Scoreboard()
middle_line = Line()


#movement controls
screen.onkeypress(fun=r_paddle.move_up, key="Up")
screen.onkeypress(fun=r_paddle.move_down, key="Down")
screen.onkeypress(fun=l_paddle.move_up, key="w")
screen.onkeypress(fun=l_paddle.move_down, key="s")

is_game_over = False
while not is_game_over:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()

    #detecting collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.wall_bounce()

    #detecting collision with the paddles
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() < -320:
        ball.paddle_bounce()

    #detect collision if right paddle miss to hit the ball
    if ball.xcor() > 380:
        ball.reset_location()
        scoreboard.add_l_point()

    #detect collision if left paddle miss to hit the ball
    if ball.xcor() < -380:
        ball.reset_location()
        scoreboard.add_r_point()

screen.exitonclick()