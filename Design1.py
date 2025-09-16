import turtle as t
import random as r

win = t.getscreen()
win.title("My Project Design")
win.bgcolor("black")
tut = t.Turtle()
tut.color("white")

l = ["red", "magenta", "blue", "cyan", "green", "yellow", "white"]

def design1():
    #win.resetscreen()
    tut.speed(0)

    for i in range(4):
        tut.lt(90)
        tut.fd(100)
    tut.rt(10)
design1()