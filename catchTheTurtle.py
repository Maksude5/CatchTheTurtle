
import turtle
from random import randint
from turtle import Screen
import time

class MyTurtle(turtle.Turtle):

    def __init__(self):
        super().__init__()    #Ebeveyn sınıfın (turtle.Turtle) __init__ metodunu çağırır
        self.penup()
        self.shape("turtle")
        self.color("brown")
        self.turtlesize()
        self.speed(5)
        self.score = 0



    def move_random(self):
        self.setheading(randint(0, 360))

        random_x=randint(-350,350)
        random_y=randint(-250,250)
        rand_x=randint(1,2)

        self.goto(random_x,random_y)
        self.turtlesize(rand_x, rand_x)

    def update_score(self,x,y):
        if self.distance(x,y) < 15:
           self.score+=1
           update_score_display(self.score)


screen=Screen()
screen.bgcolor("lightgreen")
screen.setup(800,600)
my_turtle = MyTurtle()

score_display=turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)

time_display=turtle.Turtle()
time_display.hideturtle()
time_display.penup()
time_display.goto(0, 230)

time_left=20

def update_score_display(score):
    """Ekrandaki puanı günceller."""
    score_display.clear()  # Önceki puanı sil
    score_display.write(f"SCORE: {score}", align="center", font=("Arial", 24, "normal"))

def update_timer_display():
    """Ekrandaki süreyi günceller."""
    global time_left
    time_display.clear()
    if time_left > 0:
        time_display.write(f"Time: {time_left} saniye", align="center", font=("Arial", 18, "normal"))
        time_left -= 1
        screen.ontimer(update_timer_display, 1000)  # 1 saniye sonra tekrar çağır
    else:
        end_game()


def end_game():
    """Oyunu bitirir."""
    screen.onclick(None)  # Fare tıklamalarını devre dışı bırak
    time_display.clear()
    time_display.write("Süre doldu! Oyun bitti.", align="center", font=("Arial", 24, "bold"))
    my_turtle.hideturtle()

def on_click(x,y):
    my_turtle.update_score(x,y)

screen.onclick(on_click)


def move_turtle():
    """Kaplumbağayı hareket ettirir."""
    if time_left > 0:  # Süre bitmediyse kaplumbağa hareket etsin
        my_turtle.move_random()  # Kaplumbağayı rastgele bir konuma taşı
        screen.ontimer(move_turtle, 1000)  # 1 saniye sonra tekrar çağır


update_score_display(0)
update_timer_display()
move_turtle()

turtle.mainloop()