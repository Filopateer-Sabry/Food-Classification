Food Classification
Description
Food Classification is a Python project that uses computer vision to detect and classify fruits in real time through a laptop camera.

The project uses OpenCV to capture video frames and process the camera image. It converts the frames to the HSV color space and uses color-based masks to detect different fruits.

Supported Fruits
The current version can detect:

🍌 Banana
🍓 Strawberry
🍊 Orange
The py2.py version detects Banana and Strawberry, while py3.py extends the detection to include Orange.

How It Works
The program opens the laptop camera.
Each camera frame is converted from BGR to HSV.
Color ranges are defined for each supported fruit.
Binary masks are created for the selected colors.
Morphological operations are applied to improve the masks.
The program detects contours in the masks.
Detected objects larger than a specified area are surrounded by bounding boxes.
The fruit name is displayed above the detected object.
Technologies Used
Python
OpenCV
NumPy
Tkinter for obtaining the screen dimensions in py3.py
Project Files
py2.py
A real-time fruit detection program that uses the laptop camera to detect:

Banana
Strawberry
It uses HSV color ranges and contour detection to locate the fruits.

py3.py
An extended version of the project that detects:

Banana
Strawberry
Orange
It also adjusts the camera/video display according to the laptop screen dimensions.

test.py
A Python file included in the project for testing the computer-vision functionality.

Installation
Install Python, then install the required libraries:

pip install opencv-python numpy
Running the Project
Run the main version using:

python py3.py
or run the earlier version:

python py2.py
Make sure your computer has a working camera and that Python has permission to access it.

Controls
While the camera window is running, press:

q
to exit the program.

Notes
The detection is based primarily on the color of the fruit in the camera image. Therefore, lighting conditions, background colors, camera quality, and the appearance of the fruit can affect the detection results.

Author
Filopateer Sabry