"""
Gesture recognition publisher for Pi Robot

For gesture recognition, the MediaPipe Gesture Recognizer model contained in the /models folder 
in this repository to convert hand poses into robot commands, published as std_msgs/String on
 ``/pirobot/command`` for the ``motionsub`` node to then control the Pi Robot.

Gesture commands to control the robot

    Closed_Fist                 -> UP (forward)
    ILoveYou                    -> DOWN   (backward)
    Pointing up                 -> LEFT
    Victory                     -> RIGHT

    Open_Palm                   -> STOP
    No hand                     -> STOP
    Anything else               -> STOP

"""

# Imports
import time # To allow for timestamps
from pathlib import Path # For finding model file
import cv2 # Handles camera frames and display
import mediapipe as mp # For identifying hand gestures
from libcamera import Transform # To control the pi camera
from picamera2 import Picamera2

# ROS2 Imports
import rclpy
from rclpy.node import Node
from ament_index_python.packages import get_package_share_directory
from std_msgs.msg import String


# Commands for the robot contrl
STOP = "STOP"
UP = "UP"
DOWN = "DOWN"
LEFT = "LEFT"
RIGHT = "RIGHT"


# Gesture publisher node
class GestureRecognitionPublisher(Node):
	def __init__(self):
		super().__init__("gesture_recognition_publisher")
		
		self.publisher_ = self.create_publisher(String, "/pirobot/command",10,)
		
		self.last_timestamp = 0 # Timestamp for frames
		self.last_label = None # Sets starting hand gesture to none
		self.last_command = None # Track the last command
		
		# Identify mediapipe model and print error if missing
		package_share = Path(get_package_share_directory("pirobot"))
		self.model_path = package_share / "models" / "gesture_recognizer.task"
		if not self.model_path.is_file():
			raise FileNotFoundError(f"Model not found: {self.model_path}")
				
		# Setup mediapipe gesture recognizer
		options = mp.tasks.vision.GestureRecognizerOptions(
        base_options=mp.tasks.BaseOptions(
        model_asset_path=str(self.model_path)),
        running_mode=mp.tasks.vision.RunningMode.VIDEO, # Sets model to process video frames
        num_hands=1,) # Only track one hand

		# Loads the model
		self.recognizer = (mp.tasks.vision.GestureRecognizer.create_from_options(options))
        
        # Configure the Pi camera
		self.camera = Picamera2()
		config = self.camera.create_preview_configuration(
			main={"size": (640, 480), "format": "RGB888"},
			# Flips images
			transform=Transform(hflip=1, vflip=0),)
		# Apply settings and start camera
		self.camera.configure(config)
		self.camera.start()
		
		# Calls process_frame 10 times per second
		self.timer = self.create_timer(0.1, self.process_frame)
		
		
	def process_frame(self):
		# Capture a frame from Pi camera
		frame = self.camera.capture_array()
		
		# Convert frame to RGB and format for mediapipe
		rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
		mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame,)
        
        # Increase video timestamp over time
		timestamp = max(int(time.monotonic() * 1000), self.last_timestamp + 1)
		self.last_timestamp = timestamp

        # Run gesture recognition on the frame
		result = self.recognizer.recognize_for_video(mp_image, timestamp)
        
        # Output the detected gesture
		gesture_name = None
		if result.gestures and result.gestures[0]:
			gesture = result.gestures[0][0]
			gesture_name = gesture.category_name
			label = f"{gesture_name} ({gesture.score:.2f})"
		elif result.hand_landmarks:
			label = "Hand found; gesture not recognised"
		else:
			label = "No hand found"

        # Only output result when the gesture changes
		if label != self.last_label:
			self.get_logger().info(f"Detected: {label}")
			self.last_label = label
		
		# Convert gesture into command by calling command_for_gesture
		command = self.command_for_gesture(gesture_name)
		
		# Create ROS messege and only send command when gesture changes
		if command != self.last_command:
			message = String() # Create ROS string message
			message.data = command
			self.publisher_.publish(message) # Publish gesture command
			self.get_logger().info(f"Publishing command: {command}")
			self.last_command = command # Remember to detect when it changes
		
		# Generate camera window and gesture text
		cv2.putText(frame, label, (10, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2,)	
		cv2.imshow("Gesture camera", frame)
		if cv2.waitKey(1) & 0xFF == ord("q"): # Closes when q pressed
			raise SystemExit
		
	
	
	def command_for_gesture(self, label):
		# Match gesture labels to motor control commands
		gesture_commands = {
		"Closed_Fist": UP,
		"ILoveYou": DOWN,
		"Pointing_Up": LEFT,
		"Victory": RIGHT,
		"Open_Palm": STOP, }
		
		# Return command or STOP for no hand or unrecognised gesture
		return gesture_commands.get(label, STOP)

	def destroy_node(self):
		# Send STOP command before publisher shuts down
		stop_messege = String()
		stop_messege.data = STOP
		self.publisher_.publish(stop_messege)
		time.sleep(0.05) # WAit a moment for message to send
		
		# Close model and Pi camera
		self.recognizer.close()
		self.camera.stop()
		self.camera.close()
		cv2.destroyAllWindows()
		
		# Node cleanup
		super().destroy_node()
		
		
def main(args=None):
	# Start ROS 2
	rclpy.init(args=args)
		
	# Create node
	node = GestureRecognitionPublisher()
		
	try:
		rclpy.spin(node)
			
	except (KeyboardInterrupt, SystemExit):
		pass # Use keyboard interrupt to stop the node
			
	finally:
		if rclpy.ok():
			rclpy.shutdown()
				
# Run main when file is launched directly			
if __name__ == "__main__":
		main()


