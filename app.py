import tkinter as tk
from main import start_detection

def start_app():
    username = user_entry.get()
    choice = cam_choice.get()

    if not username or not choice:
        return  # ignore if empty

    # Map dropdown choices to actual sources
    if choice == "Laptop Camera":
        start_detection(0)  # built-in webcam
    elif choice == "Mobile Camera":
        # Replace with your mobile IP camera URL
        start_detection("http://10.125.118.140:8080/video")
    elif choice == "Car Camera":
        start_detection(1)  # external USB camera

root = tk.Tk()
root.title("Intellicollision System")

# Full screen
root.attributes("-fullscreen", True)

# Outer box frame
outer_frame = tk.Frame(root, bd=8, relief="solid", padx=40, pady=40, bg="white")
outer_frame.place(relx=0.5, rely=0.5, anchor="center")

# Heading
tk.Label(outer_frame, text="Intellicollision System",
         font=("Arial", 24, "bold"), fg="blue", bg="white").pack(pady=20)

# Username
tk.Label(outer_frame, text="Enter Your Name:", font=("Arial", 18), bg="white").pack(pady=10)
user_entry = tk.Entry(outer_frame, font=("Arial", 18), width=30)
user_entry.pack(pady=10)

# Camera choice dropdown
tk.Label(outer_frame, text="Choose Camera Source:", font=("Arial", 18), bg="white").pack(pady=10)
cam_choice = tk.StringVar()
cam_choice.set("Laptop Camera")  # default option
options = ["Laptop Camera", "Mobile Camera", "Car Camera"]
tk.OptionMenu(outer_frame, cam_choice, *options).pack(pady=10)

# Buttons
tk.Button(outer_frame, text="Start Detection", font=("Arial", 20, "bold"),
          bg="green", fg="white", command=start_app).pack(pady=20)

tk.Button(outer_frame, text="Exit", font=("Arial", 20),
          bg="red", fg="white", command=root.destroy).pack(pady=10)

root.mainloop()