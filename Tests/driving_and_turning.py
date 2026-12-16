# Driving and turning
import RPi.GPIO as GPIO
import time

# Set GPIO modes
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Set variables for GPIO motor pins
pinMotorAForward = 10
pinMotorABackwards = 9
pinMotorBForward = 8
pinMotorBBackward = 7

# Set GPIO pins
GPIO.setup(pinMotorAForward, GPIO.OUT)
GPIO.setup(pinMotorABackwards, GPIO.OUT)
GPIO.setup(pinMotorBForward, GPIO.OUT)
GPIO.setup(pinMotorBBackward, GPIO.OUT)

# Turn off all the motors
def stopmotors():
	GPIO.output(pinMotorAForward, 0)
	GPIO.output(pinMotorABackwards, 0)
	GPIO.output(pinMotorBForward, 0)
	GPIO.output(pinMotorBBackward, 0)

def forward():
	GPIO.output(pinMotorAForward, 1)
	GPIO.output(pinMotorABackwards, 0)
	GPIO.output(pinMotorBForward, 1)
	GPIO.output(pinMotorBBackward, 0)
	
def backward():
	GPIO.output(pinMotorAForward, 0)
	GPIO.output(pinMotorABackwards, 1)
	GPIO.output(pinMotorBForward, 0)
	GPIO.output(pinMotorBBackward, 1)
	
def turnleft():
	GPIO.output(pinMotorAForward, 0)
	GPIO.output(pinMotorABackwards, 1)
	GPIO.output(pinMotorBForward, 1)
	GPIO.output(pinMotorBBackward, 0)
	
def turnright():
	GPIO.output(pinMotorAForward, 1)
	GPIO.output(pinMotorABackwards, 0)
	GPIO.output(pinMotorBForward, 0)
	GPIO.output(pinMotorBBackward, 1)
	
####
forward()
time.sleep(0.5)
backward()
time.sleep(0.5)
turnleft()
time.sleep(0.5)
turnright()
time.sleep(0.5)
stopmotors()

GPIO.cleanup()
