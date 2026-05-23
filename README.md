# YOLOv5 Real-Time Object Detection System

## About
A real-time object detection system powered by YOLOv5 that detects
80+ objects including people, vehicles, and traffic signs using
a webcam or video feed — simulating a self-driving car perception module.

## Technologies Used
- Python 3.x
- YOLOv5 (Ultralytics)
- PyTorch
- OpenCV
- Pre-trained COCO dataset weights (yolov5s.pt)

## Features
- Real-time webcam object detection
- Static image detection
- Traffic video detection
- Menu-driven interface
- Detects 80+ object classes

## How to Run

1. Clone YOLOv5:
git clone https://github.com/ultralytics/yolov5.git

2. Install dependencies:
pip install -r yolov5/requirements.txt

3. Run the detector:
python yolo_detector.py

4. Select detection mode:
   1 - Webcam (Real-time)
   2 - Image file
   3 - Traffic Video (Direct)
   4 - Sample image (bus.jpg)

## Objects It Can Detect
Person, Car, Truck, Bus, Motorcycle, Bicycle,
Traffic Light, Stop Sign, Dog, Cat, Chair,
Laptop, Phone and 67 more!

## Project
Built as part of Final Training Project - AI/ML Course
Simulates the perception module of a self-driving car.