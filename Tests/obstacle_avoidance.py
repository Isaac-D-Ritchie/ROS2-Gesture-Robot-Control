# Obstacle Avoidance Program


# IMport the libraries
import RPi.GPIO as GPIO
import time


# Set GPIO modes
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)


# Set variables for GPIO motor Pins
pinMotorAForward = 10
pinMotorABackward = 9
pinMotorBForward = 8
pinMotorBBackward = 7
pinTrigger = 17
pinEcho = 18


# PWM parameters
Frequency = 20
DutyCycleA = 30
DutyCycleB = 30
Stop = 0


# Set the GPIO Pin Mode
GPIO.setup(pinMotorAForward, GPIO.OUT)
GPIO.setup(pinMotorABackward, GPIO.OUT)
GPIO.setup(pinMotorBForward, GPIO.OUT)
GPIO.setup(pinMotorBBackward, GPIO.OUT)
GPIO.setup(pinTrigger, GPIO.OUT)
GPIO.setup(pinEcho, GPIO.IN)


# Distance variables
howNear = 10
reverseSetTime = 0.5
turnTime = 0.75


# Set the GPIO to Software PWM at 'Frequency' Hertz
pwmMotorAForward = GPIO.PWM(pinMotorAForward, Frequency)
pwmMotorABackward = GPIO.PWM(pinMotorABackward, Frequency)
pwmMotorBForward = GPIO.PWM(pinMotorBForward, Frequency)
pwmMotorBBackward = GPIO.PWM(pinMotorBBackward, Frequency)


# set the duty cycle for software PWM - initially to 0
pwmMotorAForward.start(Stop)
pwmMotorABackward.start(Stop)
pwmMotorBForward.start(Stop)
pwmMotorBBackward.start(Stop)


# Functions for movement
def stopmotors():
    pwmMotorAForward.ChangeDutyCycle(Stop)
    pwmMotorABackward.ChangeDutyCycle(Stop)
    pwmMotorBForward.ChangeDutyCycle(Stop)
    pwmMotorBBackward.ChangeDutyCycle(Stop)
    print('Motors stopped')


def forward():
    pwmMotorAForward.ChangeDutyCycle(DutyCycleA)
    pwmMotorABackward.ChangeDutyCycle(Stop)
    pwmMotorBForward.ChangeDutyCycle(DutyCycleB)
    pwmMotorBBackward.ChangeDutyCycle(Stop)
    print('Moving forward')


def backward():
    pwmMotorAForward.ChangeDutyCycle(Stop)
    pwmMotorABackward.ChangeDutyCycle(DutyCycleA)
    pwmMotorBForward.ChangeDutyCycle(Stop)
    pwmMotorBBackward.ChangeDutyCycle(DutyCycleB)
    print('Moving backward')


def turnleft():
    pwmMotorAForward.ChangeDutyCycle(Stop)
    pwmMotorABackward.ChangeDutyCycle(DutyCycleA)
    pwmMotorBForward.ChangeDutyCycle(DutyCycleB)
    pwmMotorBBackward.ChangeDutyCycle(Stop)
    print('Turning left')


def turnright():
    pwmMotorAForward.ChangeDutyCycle(DutyCycleA)
    pwmMotorABackward.ChangeDutyCycle(Stop)
    pwmMotorBForward.ChangeDutyCycle(Stop)
    pwmMotorBBackward.ChangeDutyCycle(DutyCycleB)
    print('Turning right')


# Functions for obstacle avoidance
def measure():
	GPIO.output(pinTrigger, True)
	time.sleep(0.00001)
	GPIO.output(pinTrigger, False)
	
	startTime = time.time()
	stopTime = startTime
	
	while GPIO.input(pinEcho) == 0:
		startTime = time.time()
		stopTime = startTime
		
	while GPIO.input(pinEcho) == 1:
		stopTime = time.time()
		if stopTime - startTime >= 0.04:
			print('YOu are too close for me to see.')
			stopTime = startTime
			break
			
	elapsedTime = stopTime - startTime
	distance = (elapsedTime * 34300) / 2
	
	return distance
	
	
def isnearobstacle(localHowNear):
	distance = measure()
	
	print('Is near obstacle: ' + str(distance))
	if distance < localHowNear:
		return True
	else:
		return False
		

def avoidobstacle():
	backward()
	time.sleep(reverseSetTime)
	stopmotors()
	
	turnright()
	time.sleep(reverseSetTime)
	stopmotors()
	
	
###########
try:
	GPIO.output(pinTrigger, False)
	
	# Allow module to settle
	time.sleep(0.1)
	
	while True:
		forward()
		time.sleep(0.1)
		if isnearobstacle(howNear):
			stopmotors()
			avoidobstacle()
except keyboardInterrupt():
	GPIO.cleanup()
