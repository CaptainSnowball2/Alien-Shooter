import pgzrun
import random
WIDTH=1000
HEIGHT=1000
A=Actor("alien")
A.x=500
A.y=500

GoodShot="Shoot the alien"
def draw():
    screen.fill("Black")
    A.draw()
    screen.draw.text("+1 alien",(900,900))
    screen.draw.text(GoodShot,(870,940))
def on_mouse_down(pos):
    global GoodShot
    if A.collidepoint(pos):
        A.x=random.randint(100,900)
        A.y=random.randint(100,900)
        GoodShot="You shot a alien "
    else:
        GoodShot="You suck"
pgzrun.go()