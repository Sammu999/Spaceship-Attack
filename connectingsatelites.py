import pgzrun
import random

WIDTH=600
HEIGHT=500
TITLE="Connecting Satellites"

#Game Variables
satellites=[]
num_satellites=10
current_satellite=0
lines=[]

#Satellites
for i in range(num_satellites):
    satellite=Actor ("satellite")
    satellite.pos = random.randint (50,WIDTH-50),random.randint (50,HEIGHT-50)
    satellites.append(satellite)

def draw():
    screen.blit ("space_background",(0,0))
    n=1
    for satellite in satellites:
        satellite.draw()
        screen.draw.text(str(n),(satellite.x-20,satellite.y-50),fontsize=40,color="blue")
        n+=1

    for line in lines:
        screen.draw.line(line[0],line[1],"red")

def on_mouse_down(pos):
    global current_satellite, lines
    if current_satellite < num_satellites:
        if satellites[current_satellite].collidepoint(pos):
            if current_satellite > 0:
                lines.append([satellites[current_satellite-1].pos,satellites[current_satellite].pos])
            current_satellite+=1
        else:
            current_satellite = 0
            lines = []
        


pgzrun.go()

