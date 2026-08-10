from ultralytics import YOLO
import cv2
import os

# Load trained YOLOv8 model
model = YOLO("models/best.pt")


def detect_video(input_video, output_video):

    cap = cv2.VideoCapture(input_video)

    if not cap.isOpened():
        raise Exception("Unable to open video.")

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fps = cap.get(cv2.CAP_PROP_FPS)

    # Some videos return 0 FPS
    if fps == 0:
        fps = 30

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    out = cv2.VideoWriter(
        output_video,
        fourcc,
        fps,
        (width, height)
    )

    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1
        print("Processing frame:", frame_count)

        results = model.predict(frame, verbose=False)

        annotated_frame = results[0].plot()

        out.write(annotated_frame)

    print("Total frames processed:", frame_count)

    cap.release()
    out.release()
    cv2.destroyAllWindows()

    print("Video saved to:", output_video)
    print("File exists:", os.path.exists(output_video))

    if os.path.exists(output_video):
        print("File size:", os.path.getsize(output_video), "bytes")