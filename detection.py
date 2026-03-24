import cv2
import time
import json
import winsound
import numpy as np
from ultralytics import YOLO
from tracker import CentroidTracker
from collision import detect_collision

def start_detection(camera_index, username):
    model = YOLO("yolov8n.pt")
    cap = cv2.VideoCapture(int(camera_index))
    tracker = CentroidTracker()

    print("Detection started for:", username)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        boxes = []

        for result in results:
            for box in result.boxes:
                cls = int(box.cls[0])
                if cls in [2, 5, 7]:  # vehicles
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    boxes.append([x1, y1, x2, y2])
                    cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

        objects = tracker.update(boxes)
        object_data = [(obj_id, center) for obj_id, center in objects.items()]

        collisions = detect_collision(object_data, distance_threshold=100)

        if collisions:
            cv2.putText(frame,"⚠ COLLISION WARNING ⚠",
                        (50,50), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0,0,255), 4)
            winsound.Beep(1500, 600)
            save_history(username, collisions)

        cv2.imshow("Intellicollision", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def save_history(username, collisions):
    try:
        with open("history.json","r") as f:
            data = json.load(f)
    except:
        data = {}

    if username not in data:
        data[username] = []

    data[username].append({
        "time": time.strftime("%H:%M:%S"),
        "collisions": str(collisions)
    })

    with open("history.json","w") as f:
        json.dump(data,f,indent=4)