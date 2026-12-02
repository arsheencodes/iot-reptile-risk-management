import os
import subprocess
import xml.etree.ElementTree as ET
from time import sleep

import cv2
import RPi.GPIO as GPIO

# GPIO Pin Setup
MOTION_SENSOR_PIN = 17      # GPIO pin for PIR motion sensor
BUZZER_PIN = 18             # GPIO pin for buzzer
LED_PIN = 27                # GPIO pin for LED
ARDUINO_TRIGGER_PIN = 22    # GPIO pin to trigger Arduino Nano
ARDUINO_STATUS_PIN = 23     # GPIO pin to receive status from Arduino Nano

# Path to test images
test_image_dir = r"/media/ajay/bootfs/farmers project/images"  # Update this path for your environment
categories = ["positive", "negative"]

# Initialize GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(MOTION_SENSOR_PIN, GPIO.IN)
GPIO.setup(BUZZER_PIN, GPIO.OUT)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.setup(ARDUINO_TRIGGER_PIN, GPIO.OUT)
GPIO.setup(ARDUINO_STATUS_PIN, GPIO.IN)
GPIO.output(ARDUINO_TRIGGER_PIN, GPIO.LOW)  # Ensure trigger is off initially


def parse_annotation(xml_path):
    """Parse a Pascal VOC XML annotation file and return snake bounding boxes."""
    if not os.path.exists(xml_path):
        print(f"Error: Annotation file {xml_path} not found.")
        return []
    tree = ET.parse(xml_path)
    root = tree.getroot()
    objects = root.findall("object")
    boxes = []
    for obj in objects:
        name = obj.find("name").text
        if name == "snake":
            bndbox = obj.find("bndbox")
            xmin = int(bndbox.find("xmin").text)
            ymin = int(bndbox.find("ymin").text)
            xmax = int(bndbox.find("xmax").text)
            ymax = int(bndbox.find("ymax").text)
            boxes.append((xmin, ymin, xmax - xmin, ymax - ymin))
    return boxes


def detect_snake(image_path, annotation_path=None):
    """Detect snake presence using annotations or a trained TFLite model."""
    if annotation_path:
        boxes = parse_annotation(annotation_path)
    else:
        # Placeholder: integrate TensorFlow Lite inference on captured image_path
        boxes = []
    return len(boxes) > 0, boxes


def capture_image(output_path):
    """Capture an image from the Raspberry Pi Camera using libcamera-jpeg."""
    try:
        subprocess.run(
            ["libcamera-jpeg", "-o", output_path, "--width", "640", "--height", "480"],
            check=True,
        )
        print(f"Image captured and saved as {output_path}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error capturing image: {e}")
        return False


def trigger_first_alert():
    """Trigger local LED and buzzer alert."""
    print("First Alert: Snake detected! Activating LED and Buzzer...")
    GPIO.output(BUZZER_PIN, GPIO.HIGH)
    GPIO.output(LED_PIN, GPIO.HIGH)
    sleep(2)
    GPIO.output(BUZZER_PIN, GPIO.LOW)
    GPIO.output(LED_PIN, GPIO.LOW)


def trigger_second_alert():
    """Trigger Arduino Nano over GPIO for body-temperature monitoring."""
    print("Second Alert: Triggering Arduino Nano for temperature measurement...")
    GPIO.output(ARDUINO_TRIGGER_PIN, GPIO.HIGH)
    sleep(1)
    GPIO.output(ARDUINO_TRIGGER_PIN, GPIO.LOW)

    print("Waiting for Arduino status...")
    while True:
        if GPIO.input(ARDUINO_STATUS_PIN) == GPIO.HIGH:
            print("Status: Danger! Temperature is unsafe.")
            break
        elif GPIO.input(ARDUINO_STATUS_PIN) == GPIO.LOW:
            print("Status: Safe. Temperature is within range.")
            break
        sleep(0.1)


def capture_and_test():
    """Capture an image on motion trigger and run snake detection."""
    temp_image_path = "temp_image.jpg"
    if not capture_image(temp_image_path):
        return
    result, boxes = detect_snake(temp_image_path)
    if result:
        trigger_first_alert()
        trigger_second_alert()
    else:
        print("No snake detected.")


def test_dataset():
    """Evaluate snake detection across labeled positive/negative test folders."""
    for category in categories:
        print(f"Testing category: {category}")
        folder = os.path.join(test_image_dir, category)
        for file_name in os.listdir(folder):
            if not file_name.lower().endswith(".jpg"):
                continue
            file_path = os.path.join(folder, file_name)
            annotation_path = file_path.replace(".jpg", ".xml")
            result, boxes = detect_snake(file_path, annotation_path)
            print(f"Image: {file_name}, Snake Detected: {result}")
            if result:
                image = cv2.imread(file_path)
                if image is not None:
                    for (x, y, w, h) in boxes:
                        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.imshow("Detection", image)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                trigger_first_alert()
                trigger_second_alert()
            sleep(2)
            print("-" * 50)


def monitor_motion():
    """Continuously poll PIR sensor and trigger camera capture on motion."""
    try:
        print("Monitoring for motion...")
        while True:
            if GPIO.input(MOTION_SENSOR_PIN):
                print("Motion detected!")
                capture_and_test()
                sleep(5)
            sleep(0.1)
    except KeyboardInterrupt:
        print("Exiting motion monitoring.")
    finally:
        GPIO.cleanup()


def main():
    while True:
        print("\nChoose an option:")
        print("1. Test on dataset")
        print("2. Start motion monitoring")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            test_dataset()
        elif choice == "2":
            monitor_motion()
        elif choice == "3":
            print("Exiting the program.")
            GPIO.cleanup()
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
