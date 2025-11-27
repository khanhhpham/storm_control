
import matplotlib
import os
import subprocess
import psutil
import numpy as np
import time
matplotlib.use("TkAgg")
try:
    from matplotlib.backends.backend_tkagg import NavigationToolbar2TkAgg
except ImportError:
    from matplotlib.backends.backend_tkagg import NavigationToolbar2Tk as NavigationToolbar2TkAgg
from matplotlib.figure import Figure
import matplotlib.animation as animation
from mpl_toolkits.axes_grid1 import make_axes_locatable

from matplotlib import style

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageGrab
import h5py
import pickle 
from tcpMessage import TCPMessage
import tcpCommunications as tcpCommunications
import tcpClient as tcpClient
class Data_Analysis(tk.Tk):

    def __init__(self, *args, **kwargs):
        
        tk.Tk.__init__(self, *args, **kwargs)

        tk.Tk.iconbitmap(self, default="clienticon.ico")
        tk.Tk.wm_title(self, "Analysis")
        
        
        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand = True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        menubar = tk.Menu(container)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Exit", command=quit)
        menubar.add_cascade(label="File", menu=filemenu)



        tk.Tk.config(self, menu=menubar)

        self.frames = {}

        for F in (StartPage, PageOne, PageTwo):

            frame = F(container, self)
            

            self.frames[F] = frame

            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(StartPage)

    def show_frame(self, cont):

        frame = self.frames[cont]
        frame.tkraise()

        
class StartPage(tk.Frame):

    def __init__(self, parent, controller):
        tk.Frame.__init__(self,parent)
        label = tk.Label(self, text="Start Page")
        label.pack(pady=10,padx=10)

        button = ttk.Button(self, text="Visit Page 1",
                            command=lambda: controller.show_frame(PageOne))
        button.pack()

        button2 = ttk.Button(self, text="Visit Page 2",
                            command=lambda: controller.show_frame(PageTwo))
        button2.pack()

class PageOne(tk.Frame):

    def __init__(self, parent, controller):
        self.client = tcpClient.TCPClient(port = 9500, server_name = "Test", verbose = True)

        self.client.messageReceived.connect(self.handleMessageReceived)
        self.client.startCommunication()

        self.message_ID = 1
        fluidics_flag = 0

        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Page One!!!")
        label.pack(pady=10,padx=10)

        button1 = ttk.Button(self, text="Back to Home",
                            command=lambda: controller.show_frame(StartPage))
        button1.pack()

        button2 = ttk.Button(self, text="Page Two",
                            command=lambda: controller.show_frame(PageTwo))
        button2.pack()
        
        button3 = ttk.Button(self, text="Run Fluidics Test",
                            command=self.send_tcp_message("Kilroy Protocol", {"name": "change_ports"}))
        button3.pack()

    def send_tcp_message(self, message, data):
        loaded_message = TCPMessage(message_type = message, message_data = data)
        self.client.sendMessage(loaded_message)
        self.sent_message = message
        self.message_ID += 1
        
    def handleMessageReceived(self, message):
        #print(inspect.stack()) used for debugging
        """
        Handle new message.
        """
        # Handle responses to messages
        if (self.sent_message.getID() == message.getID()):
            print(message)
        else:
            print("Received an unexpected message")


class PageTwo(tk.Frame):

    def __init__(self, parent, controller):        
        tk.Frame.__init__(self, parent)
        label = tk.Label(self, text="Scan Page!")
        label.pack(pady=10,padx=10)
        #self.canvas.get_tk_widget().configure(bg='white')
        button1 = ttk.Button(self, text="Back to Home",
                            command=lambda: controller.show_frame(StartPage))
        button1.pack()

app = Data_Analysis()
#app.geometry("1280x720")

#ani = animation.FuncAnimation(f_2, animate, interval=1000)

app.mainloop()