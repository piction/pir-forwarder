from gpiozero import LED,Button
from time import sleep
from signal import pause

forward1 = LED(17)
forward2 = LED(27)
forward3 = LED(22)
forward4 = LED(10)
forward5= LED(9)
forward6= LED(11)
forward7= LED(0)
forward8= LED(5)
forward9= LED(6)
forward10= LED(13)

pir1 = Button(14,False)
pir2 = Button(15,False)
pir3 = Button(18,False)
pir4 = Button(23,False)
pir5 = Button(24,False)
pir6 = Button(25,False)
pir7 = Button(8,False)
pir8 = Button(7,False)
pir9 = Button(1,False)
pir10 = Button(12,False)


forward1.off()
forward2.off()
forward3.off()
forward4.off()
forward5.off()
forward6.off()
forward7.off()
forward8.off()
forward9.off()
forward10.off()

pir1.when_pressed = forward1.on
pir1.when_released = forward1.off

pir2.when_pressed = forward2.on
pir2.when_released = forward2.off

pir3.when_pressed = forward3.on
pir3.when_released = forward3.off

pir4.when_pressed = forward4.on
pir4.when_released = forward4.off

pir5.when_pressed = forward5.on
pir5.when_released = forward5.off

pir6.when_pressed = forward6.on
pir6.when_released = forward6.off

pir7.when_pressed = forward7.on
pir7.when_released = forward7.off

pir8.when_pressed = forward8.on
pir8.when_released = forward8.off

pir9.when_pressed = forward9.on
pir9.when_released = forward9.off

pir10.when_pressed = forward10.on
pir10.when_released = forward10.off
pause()
