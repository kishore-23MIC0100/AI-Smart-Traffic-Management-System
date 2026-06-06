from ultralytics import YOLO
import cv2
from database import TrafficData, session
from datetime import datetime

# Load YOLO Model
model = YOLO("yolov8n.pt")

# Load Video
video_path = "videos/traffic.mp4"
cap = cv2.VideoCapture(video_path)

frame_counter = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_counter += 1

    results = model(frame)

    vehicle_count = 0
    emergency_detected = False

    for r in results:

        for box in r.boxes:

            cls = int(box.cls[0])
            label = model.names[cls]

            if label in ["car", "truck", "bus", "motorcycle"]:

                vehicle_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Draw Bounding Box
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    label,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2
                )

                # Emergency Vehicle Logic
                if label in ["truck", "bus"]:
                    emergency_detected = True

    # Density Logic
    if emergency_detected:

        density = "EMERGENCY"
        signal_time = 90

    else:

        if vehicle_count < 10:
            density = "LOW"
            signal_time = 20

        elif vehicle_count < 20:
            density = "MEDIUM"
            signal_time = 30

        else:
            density = "HIGH"
            signal_time = 45

    # Save Every 30 Frames
    if frame_counter % 30 == 0:

        record = TrafficData(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            vehicle_count=vehicle_count,
            density=density,
            signal_time=signal_time
        )

        session.add(record)
        session.commit()

        print(
            f"[SAVED] Vehicles={vehicle_count} | "
            f"Density={density} | "
            f"Signal={signal_time}s"
        )

    # Dashboard Text

    cv2.putText(
        frame,
        f"Vehicles: {vehicle_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2
    )

    cv2.putText(
        frame,
        f"Traffic: {density}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )

    cv2.putText(
        frame,
        f"Signal Time: {signal_time}s",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    # Emergency Alert

    if emergency_detected:

        cv2.putText(
            frame,
            "EMERGENCY VEHICLE DETECTED",
            (20, 170),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )

    cv2.imshow("AI Smart Traffic Management System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
