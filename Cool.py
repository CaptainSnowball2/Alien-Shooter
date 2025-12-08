import pgzrun
import random
WIDTH=1000
HEIGHT=1000
A=Actor("cool")
A.x=500
A.y=500
D=0
GoodShot="Shoot Arno"
def draw():
    screen.fill("Black")
    A.draw()
    screen.draw.text(GoodShot,(870,940))
    screen.draw.text("score: "+str(D),(450,940))
def on_mouse_down(pos):
    global GoodShot
    global D
    if A.collidepoint(pos):
        A.x=random.randint(100,900)
        A.y=random.randint(100,900)
        GoodShot="You shot a Arno "
        D+=1
    else:
        GoodShot="You suck"
        D-=1
pgzrun.go()