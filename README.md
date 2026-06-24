# Astronomical Event Detection System

## Raspberry Pi Zero 2 W Project

Single-file implementation using Python, OpenCV, and DBSCAN

---

## Overview

This project is an automated **Astronomical Event Detection System** designed for the **Raspberry Pi Zero 2 W**.

It captures sky images, applies preprocessing techniques, and detects multiple types of astronomical events using lightweight computer vision algorithms optimized for low-power devices.

### Detected Events

* Meteor streaks
* Satellite tracks
* Star clusters
* Aurora presence
* Planetary alignment

The system is designed to run efficiently on edge hardware without requiring deep learning models.

---

## Features

* Single-file implementation for simplified deployment
* Real-time image capture using Pi Camera or USB webcam
* Image preprocessing using histogram equalization and noise reduction
* OpenCV-based detection pipeline
* DBSCAN clustering for star pattern detection
* Saves annotated detection outputs locally
* Fully offline operation (no internet required)

---

## Detection Algorithms

### Meteor Detection

Detects bright linear streaks using:

* Canny Edge Detection
* Hough Line Transform

---

### Satellite Detection

Identifies thin moving streaks using:

* Adaptive thresholding
* Contour analysis

---

### Star Cluster Detection

Uses:

* DBSCAN clustering
  to group bright pixel regions representing star formations

---

### Aurora Detection

Detects aurora activity using:

* HSV color thresholding
* Green intensity dominance analysis

---

### Planetary Alignment Detection

Detects linear alignment of bright celestial objects using:

* Hough Line Transform
* Geometric alignment estimation

---

## Hardware Requirements

* Raspberry Pi Zero 2 W (recommended)
* Pi Camera Module or USB webcam
* MicroSD card with Python 3 installed
* Power supply for Raspberry Pi

---

## Software Requirements

Install dependencies:

```bash id="a1k9dp"
pip install opencv-python numpy scikit-learn
```

---

## File Structure

```text id="m9q2ld"
astro_event_detector.py
README.md
```

---

## Implementation

All functionality is contained in a single Python file:

### `astro_event_detector.py`

Includes:

* Camera initialization and image capture
* Preprocessing pipeline
* All detection algorithms
* Event classification logic
* Image annotation and saving

---

## How to Run

```bash id="v3k9qp"
python3 astro_event_detector.py
```

---

## Output

Detected events are saved as annotated images:

```text id="z2m8qp"
meteor_capture_YYYYMMDD_HHMMSS.jpg
satellite_capture_YYYYMMDD_HHMMSS.jpg
aurora_capture_YYYYMMDD_HHMMSS.jpg
```

### Terminal Output Examples

* If events are detected:

```
Detected Events: Meteor, Satellite
```

* If no events are detected:

```
No astronomical events detected.
```

---

## How It Works

1. Raspberry Pi captures sky image using camera module
2. Image is preprocessed (noise reduction, enhancement)
3. Each detection algorithm runs sequentially
4. Results are classified and stored
5. Annotated output images are saved locally

---

## Limitations

* Performance affected under cloudy or low-visibility conditions
* Raspberry Pi Zero 2 W camera limits high-resolution accuracy
* Aurora detection is heuristic and color-threshold based
* Planetary alignment works best under clear night skies

---

## Future Improvements

* Deep learning-based classification for meteors and satellites
* Flask-based web dashboard for remote monitoring
* Time-lapse sky capture system
* Event logging with timestamps and analytics
* Multi-frame tracking for improved object detection

---

## License

This project is intended for educational and research purposes only. It may be used freely for academic and personal learning purposes.

---
