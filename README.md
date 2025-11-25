Astronomical Event Detection System

Raspberry Pi Zero 2 W Project
Single-file implementation using Python, OpenCV, and DBSCAN

Overview

This project is an automated Astronomical Event Detection System built for the Raspberry Pi Zero 2 W.
It captures sky images, preprocesses them, and identifies multiple types of astronomical events using lightweight image-processing algorithms.

Detected events include:

Meteor streaks

Satellite tracks

Star clusters

Aurora presence

Planetary alignment

The system is optimized to run on low-power hardware while maintaining accurate detection performance.

Features

Single-file implementation for easy setup on Raspberry Pi

Automatically captures sky images using the Pi Camera (or USB webcam)

Performs histogram equalization and noise reduction for preprocessing

Uses OpenCV for event identification

Saves annotated detection outputs

No external deep-learning models required

Detection Algorithms
Meteor Detection

Identifies bright linear streaks in the sky using Canny Edge Detection and Hough Line Transform.

Satellite Detection

Detects small, thin streaks using adaptive thresholding and contour analysis.

Star Cluster Detection

Uses DBSCAN clustering to group bright pixel regions representing star patterns.

Aurora Detection

Detects green-dominant regions based on HSV color thresholding.

Planetary Alignment Detection

Identifies aligned bright points using Hough Line Transform for planetary line estimation.

Hardware Requirements

Raspberry Pi Zero 2 W (recommended)

Pi Camera Module (or any USB webcam supported by OpenCV)

MicroSD card with Python 3 environment

Internet optional (not required for operation)

Software Requirements

Install dependencies using:

pip install opencv-python numpy scikit-learn

File: astro_event_detector.py

This single file includes:

Camera capture

Preprocessing

All five detection algorithms

A consolidated analysis pipeline

Saving annotated detection results

Run the system using:

python3 astro_event_detector.py


Output images will be saved in the same directory with names such as:

meteor_capture_YYYYMMDD_HHMMSS.jpg
satellite_capture_YYYYMMDD_HHMMSS.jpg
aurora_capture_YYYYMMDD_HHMMSS.jpg

Output

If events are detected, the script prints their names and saves annotated images.
If no events are detected, it prints:

No astronomical events detected.

Project Structure (Single-File)
astro_event_detector.py
README.md

How It Works

The Raspberry Pi captures an image.

The preprocessing module reduces noise and enhances detail.

Each detection method runs sequentially on the image.

Detected events are stored and saved with visual annotations.

Results are printed in the terminal.

Limitations

Low-light or cloudy conditions may reduce accuracy

Pi Zero 2 W camera sensor quality limits fine detail detection

Aurora detection is heuristic and relies on color intensity

Planetary alignment detection works best with bright, clear night skies

Future Improvements

Add deep-learning-based meteor/satellite classification

Integrate Flask web UI for remote monitoring

Add time-lapse support

Store detection logs with timestamps

Enable multi-frame tracking for better satellite detection

License

This project is open-source and may be used for academic or personal learning purposes.****
