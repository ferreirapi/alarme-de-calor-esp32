from machine import Pin
import dht
import time

led = Pin(15,Pin.OUT)
temp = dht.DHT22(Pin(14))

while True:
  temp.measure()
  temp.temperature()
  
  if temp.temperature() >= 30:
    for i in range (5):
      led.on()
      time.sleep(0.1)
      led.off()
      time.sleep(0.1)
    print("Alerta! Temperatura",temp.temperature())
  else:
    led.off()
    print("Temperatura Normal")

  time.sleep(2)  
