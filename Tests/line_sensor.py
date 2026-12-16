# Line sensor
import RPi.GPIO as GPIO
import time

# Set GPIO modes
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Set varable for GPIO pins
pinLineFollower = 25

# Set line follower pin as input
GPIO.setup(pinLineFollower, GPIO.IN)

try:
	while True:
		if GPIO.input(pinLineFollower) == 0:
			print("The sensor is seeing black")
		else:
			print("The sensor is seeing white")
		time.sleep(0.2)
except KeyboardInterrupt:
	GPIO.cleanup()
