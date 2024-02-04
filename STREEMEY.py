"""Run object detection on a live RTMP video stream."""

import cv2
import torch
import torchvision.transforms as T

# Pretrained YOLOv5 small, fetched through PyTorch Hub
model = torch.hub.load("ultralytics/yolov5", "yolov5s")
model.eval()

# Convert each frame to a 640x640 tensor
transform = T.Compose(
    [
        T.ToPILImage(),
        T.Resize(
            (640, 640)
        ),  # Resize the image to match the model's expected input size
        T.ToTensor(),
    ]
)


def detect_objects(frame, model):
    # Apply the transformations and add batch dimension
    input_tensor = transform(frame).unsqueeze(0)
    if torch.cuda.is_available():
        input_tensor = input_tensor.cuda()
        model.cuda()

    # Perform inference
    with torch.no_grad():
        outputs = model(input_tensor)

    return outputs


# RTMP Stream URL from your local RTMP server
stream_url = "rtmp://127.0.0.1/live/HJEvtL3qp"

# OpenCV to capture stream
cap = cv2.VideoCapture(stream_url)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Object detection
    detections = detect_objects(frame, model)

    # Draw boxes and labels
    for detection in detections[0]:  # Assuming the model returns a batch of detections
        # Each detection is (x1, y1, x2, y2, score, class)
        x1, y1, x2, y2, score, class_id = map(int, detection)
        label = f"Class {class_id} {score:.2f}"
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(
            frame,
            label,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            2,
        )

    # Show the frame
    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
