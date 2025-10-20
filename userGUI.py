from tkinter import *
from PIL import Image, ImageTk
import psutil
import threading
import time
import os

# widgets = GUI elements: buttons, textboxes, labels, images
# windows = serves as a container to hold or contain these widgets

selectionWindow = Tk() #brings in window, but doesn't display
selectionWindow.geometry("1920x1080") #size of window (this is standard HD 1080P size)
selectionWindow.title("RAM Tech: Computer Information") #gives title of window

ogLogo = Image.open("wssuLogo.png") #loads the original logo
resizedLogo = ogLogo.resize((50, 50)) #downsizes massive logo

wssuIcon = ImageTk.PhotoImage(resizedLogo)#calls wssu logo
selectionWindow.iconphoto(True, wssuIcon) #supposed to display logo, but not showing on mac version.
selectionWindow.config(background="#222222") #background color for window


label = Label(selectionWindow, text="RAM Tech: Computer Information",#text
                            font=('Arial',40,'bold'), #font
                            fg='#c8102e',#foreground color aka text
                            bg='white',#background color white
                            relief=RAISED,#border
                            bd=10,#border strength
                            padx=20,#space from border to text
                            pady=20,#space from border to text
                            image=wssuIcon, #calls the resized icon
                            compound='left') #makes the icon on the left
label.pack(pady=50) #just cushion from the top of the screen

# project description text laid out
projectDescription = """This project involves the design and implementation of a resource 
monitoring tool that displays real-time operating system performance metrics. 
The goal is to deepen understanding of process management, memory management, 
CPU scheduling, and I/O operations through practical development.

Main Features:

• CPU Usage: Display total utilization breakdown.

• Memory Usage: Show RAM consumption and utilization.

• Process Management: Track processes with details like state, priority, and CPU time.

• I/O Statistics: Monitor disk read/write activity.

• Interface: Provide both command-line output and an optional graphical interface.

• Extra Functionality: Allow filtering of processes by resource usage and exporting logs.

Project Components & Roles:

• System Data Collection – Queries OS system calls for CPU, memory, I/O, and process info.

• Data Processing Layer – Structures raw system data into readable metrics.

• CLI Display Module – Outputs metrics in a clear, user-friendly format.

• GUI Module – Visualizes performance in real time (graphs, charts).

• Log Export Module – Saves data snapshots for later analysis."""

descLabel = Label(selectionWindow,
                   text=projectDescription, #calls text from project description
                   font=('Arial', 16),
                   fg='white',
                   bg='#222222',
                   justify=LEFT, #how the text is aligned
                   wraplength=1500) #stops text from going too far
descLabel.pack(padx=50, pady=20)

# --- FUNCTION TO OPEN NEW MONITOR WINDOW ---
def openMonitorWindow():
    monitorWindow = Toplevel(selectionWindow)
    monitorWindow.title("System Resource Monitor")
    monitorWindow.geometry("800x600")
    monitorWindow.config(background="#222222")

    # --- LABELS ---
    cpuLabel = Label(monitorWindow, text="CPU Usage: ", font=('Consolas', 24, 'bold'),
                     fg='#c8102e', bg='#111111')
    cpuLabel.pack(pady=30)

    ramLabel = Label(monitorWindow, text="RAM Usage: ", font=('Consolas', 24, 'bold'),
                     fg='#c8102e', bg='#111111')
    ramLabel.pack(pady=30)

    diskLabel = Label(monitorWindow, text="Disk Read/Write: ", font=('Consolas', 24, 'bold'),
                      fg='#c8102e', bg='#111111')
    diskLabel.pack(pady=30)

    memLabel = Label(monitorWindow, text="Memory Usage: ", font=('Consolas', 24, 'bold'),
                      fg='#c8102e', bg='#111111')
    memLabel.pack(pady=30)

    # --- FUNCTION TO UPDATE VALUES IN REAL TIME ---
    def updateStats():
        prevDisk = psutil.disk_io_counters()
        while True:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            newDisk = psutil.disk_io_counters()
            readBytes = (newDisk.read_bytes - prevDisk.read_bytes) / (1024 * 1024)
            writeBytes = (newDisk.write_bytes - prevDisk.write_bytes) / (1024 * 1024)
            prevDisk = newDisk
            mem = psutil.virtual_memory().percent

            # Update labels
            cpuLabel.config(text=f"CPU Usage: {cpu}%")
            ramLabel.config(text=f"RAM Usage: {ram}%")
            diskLabel.config(text=f"Disk Read/Write: {readBytes:.2f} MB / {writeBytes:.2f} MB")
            memLabel.config(text=f"Memory Usage: {mem}%")
            
            time.sleep(1)

    # Run updates in a background thread to avoid freezing the GUI
    threading.Thread(target=updateStats, daemon=True).start()

# --- START MONITORING BUTTON ---
startButton = Button(selectionWindow,
                     text="Start Monitoring",
                     font=('Arial', 20, 'bold'),
                     fg='white',
                     bg='#c8102e',
                     activebackground='#a00',
                     padx=30, pady=10,
                     relief=RAISED,
                     borderwidth=5,
                     command=openMonitorWindow)
startButton.pack(pady=30)

selectionWindow.mainloop() #calls the window