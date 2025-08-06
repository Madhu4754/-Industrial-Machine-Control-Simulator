import tkinter as tk
from tkinter import messagebox
import threading
import time
import random
import logging

# Setup logging
logging.basicConfig(filename='logs/machine_status.log', level=logging.INFO, format='%(asctime)s - %(message)s')

class MachineSimulator:
    def __init__(self, master):
        self.master = master
        self.master.title("Industrial Machine Control Simulator")
        self.running = False

        self.status_label = tk.Label(master, text="Machine Status: OFF", font=("Arial", 14))
        self.status_label.pack(pady=10)

        self.start_button = tk.Button(master, text="Start Machine", command=self.start_machine, bg="green", fg="white", width=20)
        self.start_button.pack(pady=5)

        self.stop_button = tk.Button(master, text="Stop Machine", command=self.stop_machine, bg="red", fg="white", width=20)
        self.stop_button.pack(pady=5)

        self.log_area = tk.Text(master, height=10, width=50, state='disabled')
        self.log_area.pack(pady=10)

    def start_machine(self):
        if not self.running:
            self.running = True
            self.status_label.config(text="Machine Status: RUNNING", fg="green")
            self.log_message("Machine started.")
            self.thread = threading.Thread(target=self.run_machine)
            self.thread.start()

    def stop_machine(self):
        if self.running:
            self.running = False
            self.status_label.config(text="Machine Status: STOPPED", fg="red")
            self.log_message("Machine stopped.")
        else:
            self.log_message("Machine is already stopped.")

    def run_machine(self):
        while self.running:
            temp = round(random.uniform(60.0, 100.0), 2)
            rpm = random.randint(1000, 3000)
            log_msg = f"Temperature: {temp} °C, RPM: {rpm}"
            self.log_message(log_msg)
            time.sleep(3)

    def log_message(self, msg):
        logging.info(msg)
        self.log_area.config(state='normal')
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.see(tk.END)
        self.log_area.config(state='disabled')

if __name__ == '__main__':
    root = tk.Tk()
    app = MachineSimulator(root)
    root.mainloop()
