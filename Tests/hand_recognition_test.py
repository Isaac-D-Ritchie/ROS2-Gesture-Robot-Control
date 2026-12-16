# Imports
import time # To allow for timestamps
from pathlib import Path # For finding model file
import cv2 # Handles camera frames and display
import mediapipe as mp # For identifying hand gestures
from libcamera import Transform # To control the pi camera
from picamera2 import Picamera2

# Identify mediapipe model and print error if missing
model_path = Path(__file__).resolve().parent.parent / "models" / "gesture_recognizer.task"
if not model_path.is_file():
    raise FileNotFoundError(f"Model not found: {model_path}")

# Setup mediapipe gesture recognizer
options = mp.tasks.vision.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path=str(model_path)), # Loads model
    running_mode=mp.tasks.vision.RunningMode.VIDEO, # Sets model to process video frames
    num_hands=1, # Only track one hand
)

# Configure the Pi camera
camera = Picamera2()
config = camera.create_preview_configuration(
    main={"size": (640, 480), "format": "RGB888"},
    # Flips images
    transform=Transform(hflip=1, vflip=0),
)
camera.configure(config)
camera.start()


last_timestamp = 0 # Timestamp for frames
last_label = None # Sets starting hand gesture to none
 
try:
    # Load the model and keep open while processing frames
    with mp.tasks.vision.GestureRecognizer.create_from_options(options) as recognizer:
        print("Running - Press 'q' in the camera window to stop.")

        while True:
            # Capture image frame on Pi camera
            frame = camera.capture_array()

            # Convert frame to RGB and format for mediapipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame,)

            # Increase video timestamp over time
            timestamp = max(int(time.monotonic() * 1000), last_timestamp + 1)
            last_timestamp = timestamp

            # Run gesture recognition on the frame
            result = recognizer.recognize_for_video(mp_image, timestamp)

            # Output the detected gesture
            if result.gestures and result.gestures[0]:
                gesture = result.gestures[0][0]
                label = f"{gesture.category_name} ({gesture.score:.2f})"
            elif result.hand_landmarks:
                label = "Hand found; pose not recognised"
            else:
                label = "No hand found"

            # Only output result when the gesture changes
            if label != last_label:
                print(label)
                last_label = label

            # Display the camera and detected gesture label in a window 
            cv2.putText(frame, label, (10,35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2,)
            cv2.imshow("Gesture test", frame)

            # Check if 'q' was pressed to end script
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

# End script if keyboard interrupt detected
except KeyboardInterrupt:
    print("\nStopped.")

finally:
    # Closes camera and OpenCV windows when ending script
    camera.stop()
    cv2.destroyAllWindows()
