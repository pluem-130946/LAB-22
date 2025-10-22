#!/usr/bin/env python3
import rospy
from std_msgs.msg import String
import tkinter as tk

class CenterNodeGUI:
    def __init__(self):
        rospy.init_node('center', anonymous=True)

        # Subscriber
        rospy.Subscriber('/box', String, self.callback)

        # Tkinter GUI
        self.root = tk.Tk()
        self.root.title("Color Box")

        self.canvas = tk.Canvas(self.root, width=200, height=200)
        self.canvas.pack()

        # Draw rectangle, default yellow
        self.rect = self.canvas.create_rectangle(0, 0, 200, 200, fill="red")

        # Start the update loop using after(), non-blocking
        self.root.after(100, self.periodic_update)

    def callback(self, msg):
        color = "red"  # default
        if msg.data == "green":
            color = "green"
        elif msg.data == "red":
            color = "red"
        else:
           color = "yellow"
        

        # Update rectangle color
        self.canvas.itemconfig(self.rect, fill=color)

    def periodic_update(self):
        if not rospy.is_shutdown():
            self.root.update_idletasks()
            self.root.update()
            self.root.after(100, self.periodic_update)  # keep GUI responsive

if __name__ == '__main__':
    try:
        gui_node = CenterNodeGUI()
        gui_node.root.mainloop()  # start GUI main loop
    except rospy.ROSInterruptException:
        pass