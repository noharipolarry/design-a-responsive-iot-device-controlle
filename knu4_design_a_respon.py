# import necessary libraries
import tkinter as tk
from tkinter import ttk
import requests
import serial
import time

# create tkinter GUI
root = tk.Tk()
root.title("IoT Device Controller")

# create tabs
tab_control = ttk.Notebook(root)

# create tabs content
device_tab = ttk.Frame(tab_control)
control_tab = ttk.Frame(tab_control)
monitor_tab = ttk.Frame(tab_control)

# add tabs
tab_control.add(device_tab, text='Device')
tab_control.add(control_tab, text='Control')
tab_control.add(monitor_tab, text='Monitor')

# Device Tab
device_label = ttk.Label(device_tab, text="Device Settings")
device_label.pack(pady=10)

device_ip_label = ttk.Label(device_tab, text="Device IP:")
device_ip_label.pack()
device_ip_entry = ttk.Entry(device_tab, width=20)
device_ip_entry.pack()

device_port_label = ttk.Label(device_tab, text="Device Port:")
device_port_label.pack()
device_port_entry = ttk.Entry(device_tab, width=20)
device_port_entry.pack()

# Control Tab
control_label = ttk.Label(control_tab, text="Control Panel")
control_label.pack(pady=10)

on_button = ttk.Button(control_tab, text="Turn On")
on_button.pack(side=tk.LEFT, padx=10, pady=10)

off_button = ttk.Button(control_tab, text="Turn Off")
off_button.pack(side=tk.LEFT, padx=10, pady=10)

# Monitor Tab
monitor_label = ttk.Label(monitor_tab, text="Monitoring")
monitor_label.pack(pady=10)

monitor_text = tk.Text(monitor_tab, width=40, height=10)
monitor_text.pack()

# pack tab control
tab_control.pack(expand=1, fill="both")

# serial connection
ser = serial.Serial('COM3', 9600, timeout=1)

# functions
def turn_on():
    ser.write(b'1\n')

def turn_off():
    ser.write(b'0\n')

def monitor():
    while True:
        data = ser.readline().decode('utf-8').strip()
        monitor_text.insert(tk.END, data + '\n')

# button commands
on_button.config(command=turn_on)
off_button.config(command=turn_off)

# run GUI
root.mainloop()