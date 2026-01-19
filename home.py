import pgzrun
import random
WIDTH=600
HEIGHT=500
sat=[]
lines=[]
next=0
for i in range(10):
    s=Actor("satellite")
    s.x=random.randint(50,550)
    s.y=random.randint(50,450)
    sat.append(s)
def on_mouse_down(pos):
    global next
    global lines
    if sat[next].collidepoint(pos):
        if next>0:
            lines.append((sat[next-1].pos,sat[next].pos))
            print(lines)
        next+=1


def draw():
    nummber=1
    screen.blit("space",(0,0))
    for a in sat:
        a.draw()
        screen.draw.text(str(nummber),(a.x,a.y),color="red")
        nummber+=1
    for l in lines:
        screen.draw.line(l[0],l[1],"red")
pgzrun.go()