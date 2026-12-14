import make

stage = make.Stage()

stage.spike(x=150)
stage.spike(x=250)
stage.rock(x=180, y=-100, speed=2)
stage.enemy(x=340, health=5, speed=1, image="AirChild4.png")
stage.portal(x=360, final=False)

init = stage.init
play = stage.play