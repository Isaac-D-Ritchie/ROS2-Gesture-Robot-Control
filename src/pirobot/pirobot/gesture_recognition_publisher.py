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

