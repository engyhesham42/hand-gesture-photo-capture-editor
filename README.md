# Hand Gesture Controlled Photo Capture System

## Overview
This project is a real-time Computer Vision application that allows touchless photo capture using hand gestures.

The system detects a hand using a webcam, estimates the distance between the hand and camera, and applies image filters based on finger gestures.

## Features
- Real-time hand detection
- Distance estimation
- Gesture-based image capture
- Multiple filters:
  - Sharp
  - Black & White
  - Cartoon
  - Sketch

## Technologies Used
- Python
- OpenCV
- MediaPipe
- CVZone
- NumPy


## ⚠️ Environment Notes

- The project was developed using a global Python environment.
- Due to a version compatibility issue between **MediaPipe** and **Python**, the Python version was not specified inside the `requirements.txt` file.
- MediaPipe may not work correctly with newer Python versions.

✅ Recommended setup:
- Python 3.10.9 
- mediapip that is in the `requirements.txt` file.
- Install dependencies using:

## How to Run
1. Install libraries:
```
pip install -r requirements.txt
```
2. Run program:
```
python main.py
```
##  Author
Engy Hisham Hamed 
AI Undergraduate Engineer — Mansoura University