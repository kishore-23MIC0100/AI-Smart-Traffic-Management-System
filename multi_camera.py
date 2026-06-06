from ultralytics import YOLO
import cv2
import numpy as np

model = YOLO("yolov8n.pt")

capA = cv2.VideoCapture("videos/traffic.mp4")
capB = cv2.VideoCapture("videos/traffic.mp4")
capC = cv2.VideoCapture("videos/traffic.mp4")


def process_frame(frame):

    results = model(frame)

    vehicle_count = 0

    for r in results:
        for box in r.boxes:

            cls = int(box.cls[0])
            label = model.names[cls]

            if label in ["car", "bus", "truck", "motorcycle"]:
                vehicle_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

    if vehicle_count < 10:
        density = "LOW"
        signal = 20

    elif vehicle_count < 20:
        density = "MEDIUM"
        signal = 30

    else:
        density = "HIGH"
        signal = 45

    return frame, vehicle_count, density, signal


while True:

    retA, frameA = capA.read()
    retB, frameB = capB.read()
    retC, frameC = capC.read()

    if not retA:
        capA.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    if not retB:
        capB.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    if not retC:
        capC.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    frameA, countA, densityA, signalA = process_frame(frameA)
    frameB, countB, densityB, signalB = process_frame(frameB)
    frameC, countC, densityC, signalC = process_frame(frameC)

    cv2.putText(
        frameA,
        f"Junction A | Vehicles:{countA}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0,0,255),
        2
    )

    cv2.putText(
        frameB,
        f"Junction B | Vehicles:{countB}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,0,0),
        2
    )

    cv2.putText(
        frameC,
        f"Junction C | Vehicles:{countC}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0,255,0),
        2
    )

    frameA = cv2.resize(frameA, (640, 360))
    frameB = cv2.resize(frameB, (640, 360))
    frameC = cv2.resize(frameC, (640, 360))

    blank = np.zeros((360, 640, 3), dtype=np.uint8)

    top = np.hstack((frameA, frameB))
    bottom = np.hstack((frameC, blank))

    dashboard = np.vstack((top, bottom))

    cv2.putText(
        dashboard,
        f"A:{countA} {densityA} {signalA}s",
        (20,740),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.putText(
        dashboard,
        f"B:{countB} {densityB} {signalB}s",
        (420,740),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.putText(
        dashboard,
        f"C:{countC} {densityC} {signalC}s",
        (820,740),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,255,255),
        2
    )

    cv2.imshow(
        "AI Smart Traffic Control Center",
        dashboard
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

capA.release()
capB.release()
capC.release()

cv2.destroyAllWindows()
