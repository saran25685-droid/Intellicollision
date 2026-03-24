import tkinter as tk
import cv2
import time
import numpy as np
from ultralytics import YOLO
from tracker import CentroidTracker
from collision import detect_collision
import threading
import winsound  # for beep alerts on Windows

# -------------------------------
# Allowed usernames
# -------------------------------
VALID_USERNAMES = ["admin", "saran", "driver1"]  # add your valid names here

# -------------------------------
# YOLO model (pretrained on COCO)
# -------------------------------
model = YOLO("yolov8n.pt")

# -------------------------------
# Detection + Collision Logic
# -------------------------------
def start_detection(source):
    cap = cv2.VideoCapture(source)
    tracker = CentroidTracker()
    previous_positions = {}
    previous_time = time.time()

    print("Intellicollision System Started... Press Q to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        current_time = time.time()
        time_diff = current_time - previous_time
        previous_time = current_time

        results = model(frame)
        boxes = []

        # COCO class IDs: 0=person, 2=car, 3=motorcycle, 5=bus, 7=truck,
        # 16=bird, 17=cat, 18=dog, 19=horse, 20=sheep, 21=cow
        for result in results:
            for box in result.boxes:
                cls = int(box.cls[0])
                if cls in [0, 2, 3, 5, 7, 16, 17, 18, 19, 20, 21]:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    boxes.append([x1, y1, x2, y2])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

        objects = tracker.update(boxes)
        object_data = []

        for obj_id, center in objects.items():
            object_data.append((obj_id, center))
            cv2.circle(frame, center, 5, (255,0,0), -1)
            cv2.putText(frame, f"ID {obj_id}", center,
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,0,0), 2)

            if obj_id in previous_positions:
                prev_center = previous_positions[obj_id]
                distance = np.linalg.norm(np.array(center) - np.array(prev_center))
                speed = distance / time_diff if time_diff > 0 else 0
                cv2.putText(frame, f"Speed: {int(speed)}",
                            (center[0], center[1]-20),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,255), 2)

        previous_positions = {obj_id: center for obj_id, center in objects.items()}

        collisions = detect_collision(object_data)
        if collisions:
            cv2.putText(frame, "COLLISION WARNING!",
                        (50,50), cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0,0,255), 3)
            print("Collision Risk Detected:", collisions)
            threading.Thread(target=lambda: winsound.Beep(1000, 500)).start()

        cv2.imshow("Intellicollision Advanced", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# -------------------------------
# Tkinter GUI
# -------------------------------
def start_app():
    username = user_entry.get().strip()
    choice = cam_choice.get()

    # Username validation
    if username not in VALID_USERNAMES:
        tk.messagebox.showerror("Error", "Incorrect Username!")
        return

    if not choice:
        return

    if choice == "Laptop Camera":
        start_detection(0)
    elif choice == "Mobile Camera":
        # Replace with your mobile IP camera URL
        start_detection("http://10.125.118.140:8080/video")
    elif choice == "Car Camera":
        start_detection(1)

root = tk.Tk()
root.title("Intellicollision System")
root.attributes("-fullscreen", True)

outer_frame = tk.Frame(root, bd=8, relief="solid", padx=40, pady=40, bg="white")
outer_frame.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(outer_frame, text="Intellicollision System",
         font=("Arial", 24, "bold"), fg="blue", bg="white").pack(pady=20)

tk.Label(outer_frame, text="Enter Your Name:", font=("Arial", 18), bg="white").pack(pady=10)
user_entry = tk.Entry(outer_frame, font=("Arial", 18), width=30)
user_entry.pack(pady=10)

tk.Label(outer_frame, text="Choose Camera Source:", font=("Arial", 18), bg="white").pack(pady=10)
cam_choice = tk.StringVar()
cam_choice.set("Laptop Camera")
options = ["Laptop Camera", "Mobile Camera", "Car Camera"]
tk.OptionMenu(outer_frame, cam_choice, *options).pack(pady=10)

tk.Button(outer_frame, text="Start Detection", font=("Arial", 20, "bold"),
          bg="green", fg="white", command=start_app).pack(pady=20)

tk.Button(outer_frame, text="Exit", font=("Arial", 20),
          bg="red", fg="white", command=root.destroy).pack(pady=10)

# Import messagebox for error popup
import tkinter.messagebox

root.mainloop()
