# Moving Object Detection using OpenCV

## Overview

This project is a simple Moving Object Detection system built using **Python** and **OpenCV**.

The application captures live video from a webcam, detects moving objects by comparing consecutive frames, and highlights the detected object with a bounding box.

This project helped me understand the fundamentals of Computer Vision and how image processing techniques work together to detect motion.

---

## Features

* Live webcam video capture
* Motion detection in real time
* Grayscale image conversion
* Gaussian Blur for noise reduction
* Frame differencing
* Thresholding
* Contour detection
* Bounding box around moving objects

---

## Technologies Used

* Python
* OpenCV
* imutils

---

## Project Workflow

1. Capture live video from the webcam.
2. Convert each frame to grayscale.
3. Apply Gaussian Blur to reduce noise.
4. Store the first frame as the reference frame.
5. Compare the current frame with the reference frame.
6. Apply thresholding to identify moving regions.
7. Detect contours around moving objects.
8. Draw a bounding box around the detected object.
9. Display the processed video in real time.

---

## What I Learned

Through this project, I learned:

* Basics of Computer Vision
* How images are represented and processed
* Difference between images and video streams
* Frame-by-frame video processing
* Motion detection using frame differencing
* Contour detection and object localization using bounding boxes

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/moving-object-detection.git
```

Install the required libraries:

```bash
pip install opencv-python imutils
```

Run the project:

```bash
python code.py
```

---

## Future Improvements

* Detect multiple moving objects
* Save detected events automatically
* Improve detection accuracy under changing lighting conditions
* Add object tracking
* Detect specific object classes using Deep Learning

---

## Author

**Madhumitra**

This project marks one of my first steps into the field of Computer Vision, and I look forward to building more projects as I continue learning.
