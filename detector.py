from ultralytics import YOLO
import cv2

# Load trained model
model = YOLO("models/best.pt")


def detect_ppe(image_path):

    results = model.predict(source=image_path, save=False)

    annotated_image = results[0].plot()

    detected_objects = []

    for box in results[0].boxes:
        cls = int(box.cls[0])
        detected_objects.append(model.names[cls])

    return annotated_image, detected_objects