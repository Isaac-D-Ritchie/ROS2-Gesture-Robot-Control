# ROS2-Gesture-Robot-Control
This a repository contains a ROS2 package to control a raspberry Pi controlled robot using gesture recognition

The Pi Robot can be controlled using a separate  Pi with Pi camera given both systems have the ROS2 package build and are connected to the same network . 

### The Pi robot will run:
* Image publisher - To stream the robot camera data
* motion subscriber - To control the robot with commands

### The gesture recognition Pi will run:
* Image subscriber - To display the robot camera data
* gesture publisher - To send the robot gestures commands



# Installing MediaPipe environment

## 1. Clone repository
```bash
git clone https://github.com/Isaac-D-Ritchie/ROS2-Gesture-Robot-Control.git
```

## 2. Install packages
```bash
sudo apt update
cd ~/**repository path**
sudo apt install -y python3-venv python3-picamera2 python3-opencv python3-numpy python3-pil libjpeg-dev
```

## 3. Create the virtual enviroment
```bash
python3 -m venv --system-site-packages mp_env
source mp_env/bin/activate
python -m pip install --upgrade pip
```

## 4. Install MediaPipe
```bash
python -m pip install mediapipe==0.10.18 --no-deps
python -m pip install "protobuf>=4.25.3,<5.0.0" absl-py flatbuffers sounddevice attrs
python -m pip install --force-reinstall "numpy==1.24.4" "matplotlib==3.8.4"
```

## 5. Check installation
```bash
python -c "import cv2, mediapipe as mp; from picamera2 import Picamera2;
print('MediaPipe:', mp.__version__); print('OpenCV:', cv2.__version__);
print('Camera and libraries loaded')"
```

## 6. Test MediaPipe is installed with hand recognition script
```bash
cd ~/**repository path/Tests**
source mp_env/bin/activate
python hand_recognition_test.py
```



# Building ROS2 system on each Pi

## 1. Set both ROS systems to the same domain ID
```bash
# On both Pi's, run to open the ROS settings using:
nano ~/.bashr

# Scroll to the bottom and set ROS_DOMAIN_ID to the same number on both
# Any number from 0 - 101
```

## 2. Setup nodes on Pi robot
```bash
# Terminal 1 - Subscribe for motor commands
cd ~/**repository path**
source /opt/ros/jazzy/setup.bash
colcon build --base-paths src --symlink-install --packages-select pirobot
source install/setup.bash

ros2 run pirobot motionsub

# Termina 2 - Publish video data from robot
cd ~/**repository path**
source /opt/ros/jazzy/setup.bash
source install/setup.bash

ros2 run pirobot imagepub
```

## 3. Setup nodes on gesture recognition Pi
```bash
# Terminal 1 - Publish gesture controls
cd ~/**repository path**
source /opt/ros/jazzy/setup.bash
colcon build --base-paths src --symlink-install --packages-select pirobot
source install/setup.bash
source mp_env/bin/activate

python -m pirobot.gesture_recognition_publisher

# Termina  - Subscribe to robot video stream
cd ~/**repository path**
source /opt/ros/jazzy/setup.bash
source install/setup.bash

ros2 run pirobot imagesub
```