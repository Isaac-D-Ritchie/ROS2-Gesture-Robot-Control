import time
from pathlib import Path

import cv2
import mediapipe as mp
from libcamera import Transform
from picamera2 import Picamera2
 
model_path = Path(__file__).resolve().parent / "models" / "gesture_recognizer.task"
if not model_path.is_file():
    raise FileNotFoundError(f"Model not found: {model_path}")

options = mp.tasks.vision.GestureRecognizerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path=str(model_path)),
    running_mode=mp.tasks.vision.RunningMode.VIDEO,
    num_hands=1,
)
 
camera = Picamera2()
config = camera.create_preview_configuration(
    main={"size": (640, 480), "format": "RGB888"},
    transform=Transform(hflip=1, vflip=0),
)
camera.configure(config)
camera.start()

last_timestamp = 0
last_label = None
 
try:
    with mp.tasks.vision.GestureRecognizer.create_from_options(options) as recognizer:
        print("Running. Press Ctrl+C to stop.")
 
        while True:
            frame = camera.capture_array()
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb_frame,
            )

            timestamp = max(int(time.monotonic() * 1000), last_timestamp + 1)
            last_timestamp = timestamp

            result = recognizer.recognize_for_video(mp_image, timestamp)

            if result.gestures and result.gestures[0]:
                gesture = result.gestures[0][0]
                label = f"{gesture.category_name} ({gesture.score:.2f})"
            elif result.hand_landmarks:
                label = "Hand found; pose not recognised"
            else:
                label = "No hand found"
 
            if label != last_label:
                print(label)
                last_label = label
                
            cv2.putText(
				frame,
				label,
				(10,35),
				cv2.FONT_HERSHEY_SIMPLEX,
				0.7,
				(0, 255, 0),
				2,
			)
            cv2.imshow("Gesture test", frame)
			
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

except KeyboardInterrupt:
    print("\nStopped.")

finally:

    camera.stop()
