import subprocess
import sys
import os

def run_detection(source, confidence=0.25, weights='yolov5/yolov5s.pt'):
    """
    Run YOLOv5 detection on any source
    source: 0 for webcam, or path to image/video file
    confidence: minimum confidence threshold (0-1)
    weights: path to YOLOv5 model weights
    """
    print(f"\n{'='*50}")
    print("   YOLOv5 OBJECT DETECTION SYSTEM")
    print(f"{'='*50}")
    print(f"Source: {source}")
    print(f"Confidence Threshold: {confidence*100}%")
    print(f"Model: YOLOv5s (Small - Optimized for Speed)")
    print(f"{'='*50}\n")

    # Build the detection command
    command = [
        sys.executable,
        'yolov5/detect.py',
        '--source', str(source),
        '--weights', weights,
        '--conf', str(confidence),
        '--line-thickness', '2',
        '--view-img'  # Fix 1: Forces the window to open properly
                      # so Q key works correctly
    ]

    print("Starting detection...")
    print("TO STOP: Click on the detection window → Press Q")
    print("OR: Press Ctrl+C in this terminal\n")

    # Run the detection
    subprocess.run(command)

    print("\nDetection complete!")
    print("Results saved to yolov5/runs/detect/")

def main():
    # Fix 2: Traffic video path set directly
    TRAFFIC_VIDEO_PATH = r"D:\Dash\personal\internshala\Projects\yolov5-detection\yolov5\Traffic1.mp4"

    print("\n" + "="*50)
    print("   YOLOv5 DETECTION SYSTEM")
    print("="*50)
    print("1. Webcam (Real-time)")
    print("2. Image file")
    print("3. Traffic Video (Direct)")
    print("4. Sample image (bus.jpg)")
    print("="*50)

    choice = input("\nSelect option (1/2/3/4): ").strip()

    if choice == '1':
        print("\n⚠️  TO STOP WEBCAM:")
        print("Click directly on the webcam window")
        print("Then press Q on your keyboard")
        print("OR press Ctrl+C here in terminal\n")
        run_detection(source=0)

    elif choice == '2':
        path = input("Enter image file path: ").strip()
        if os.path.exists(path):
            run_detection(source=path)
        else:
            print("❌ File not found! Check the path and try again.")

    elif choice == '3':
        # Fix 2: Goes directly to Traffic1.mp4
        if os.path.exists(TRAFFIC_VIDEO_PATH):
            print(f"\n✅ Found traffic video!")
            print(f"📁 Path: {TRAFFIC_VIDEO_PATH}\n")
            run_detection(source=TRAFFIC_VIDEO_PATH)
        else:
            print("❌ Traffic video not found!")
            print(f"Make sure Traffic1.mp4 is in:")
            print(f"{TRAFFIC_VIDEO_PATH}")

    elif choice == '4':
        run_detection(source='yolov5/data/images/bus.jpg')

    else:
        print("❌ Invalid choice! Please enter 1, 2, 3 or 4.")

if __name__ == "__main__":
    main()