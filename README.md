# ROS2-Gesture-Robot-Control
This a repository contains a ROS2 package to control a raspberry pi controlled robot using gesture recognition oporated wirelessly from another raspberry pi 4 with a pi camera V2


# Installing MediaPipe environment
This installs a mp_env file into the downloaded repository location:
```bash
cd ~/**repository path**
```

## Install packages
```bash
sudo apt update
sudo apt install -y python3-venv python3-picamera2 python3-opencv python3-numpy python3-pil libjpeg-dev
```

## Create the virtual enviroment
```bash
python3 -m venv --system-site-packages mp_env
source mp_env/bin/activate
python -m pip install --upgrade pip
```

## Install MediaPipe
```bash
python -m pip install mediapipe==0.10.18 --no-deps
python -m pip install "protobuf>=4.25.3,<5.0.0" absl-py flatbuffers sounddevice attrs
```

## Check installation
```bash
python -c "import cv2, mediapipe as mp; from picamera2 import Picamera2;
print('MediaPipe:, mp.__version__); print('OpenCV:', cv2.__version__);
print('Camera and libraries loaded')"
```

## Test hand recognition
python hand_recognition_test.py
