#!/usr/bin/python
# ----------------------------------------------------------------------------------------
# A master control class to implemented a series of automated flow protocols
# using a daisy chained valve system (and eventually syringe pumps)
# ----------------------------------------------------------------------------------------
# Jeff Moffitt
# 12/28/13
# jeffmoffitt@gmail.com
# ----------------------------------------------------------------------------------------

# ----------------------------------------------------------------------------------------
# Import
# ----------------------------------------------------------------------------------------
import sys
import os
import time
from PyQt5 import QtCore, QtGui, QtWidgets
from storm_control.sc_library.tcpServer import TCPServer
import storm_control.sc_library.parameters as params
import pyautogui

c_dict = {"upload_c":  (441,820),
"live_c": (470,820),
"1": (62,925),
"2": (181,925),
"3": (305,925),
"4": (427,925),
"5": (550,925),
"6": (665,925),
"7": (793,925),
"8": (919,925),
"9": (1045,925),
"led_c": (2454,98)}
w_led = pyautogui.getWindowsWithTitle("LED")[0]
w_polygon = pyautogui.getWindowsWithTitle("Polygon")[0]
def polygon_turn_on(pattern):
	#w_polygon.maximize()
	w_led.minimize()
	pyautogui.click(c_dict["upload_c"])
	pyautogui.click(c_dict["live_c"])
	pyautogui.click(c_dict[str(pattern)])
def led_turn_on(time_wait):
	#w_led.maximize()
	w_polygon.minimize()
	pyautogui.click(c_dict["led_c"])
	print("LED on for "  + str(time_wait) )
	time.sleep(time_wait)
	pyautogui.click(c_dict["led_c"])
def polygon_turn_off():
	print("turn off polygon")
	#w_polygon.maximize()
	w_led.minimize()
	pyautogui.click(c_dict["upload_c"])
	pyautogui.click(c_dict["live_c"])


tcpServer = TCPServer(port = 2000,server_name = "dmd",verbose = True)
# ----------------------------------------------------------------------------------------
# Handle protocol request sent via TCP server
# ----------------------------------------------------------------------------------------
def handleTCPData(self, message):        
    # Confirm that message is a protocol message
    #print("THIS IS THE MESSAGE", message)
    if not message.getType() == "DMD Protocol":
        message.setError(True, "Wrong message type sent to dmd: " + message.getType())
        self.tcpServer.sendMessage(message)
    else: # Valid, non-test message                                    
        # Keep track of valid messages issued via TCP 
        self.received_message = message
        # Start the protocol
        polygon_turn_on(1)
