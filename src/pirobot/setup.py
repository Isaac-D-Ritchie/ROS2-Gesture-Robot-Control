from setuptools import find_packages, setup

package_name = 'pirobot'

model_file = "../../models/gesture_recognizer.task"

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
            
        ('share/' + package_name, ['package.xml']),
        
        ('share/' + package_name + '/models', [str(model_file)],),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Isaac Ritchie',
    maintainer_email='isaac.d.ritchie@gmail.com',
    description='ROS2 Control Interface for PiRobot',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
		'keypub=pirobot.keyboard_publisher:main',
		'motionsub=pirobot.motion_subscriber:main',
		'imagepub=pirobot.image_publisher:main',
		'imagesub=pirobot.image_subscriber:main',
		'gesturepub=pirobot.gesture_recognition_publisher:main',
        ],
    },
)
