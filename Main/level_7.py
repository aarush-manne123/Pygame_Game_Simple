import make
stage = make.Stage()

x= 200

for i in range(50):
    stage.spike(x=x)
    x+=10
stage.rock(x=300, y=-100, speed=5)
stage.enemy(x=340, health=5, speed=1, image="AirChild4.png")
stage.portal(x=360, final=True)

init = stage.init
play = stage.play