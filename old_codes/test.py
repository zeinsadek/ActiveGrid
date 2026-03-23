# PORTLAND STATE UNIVERISTY: WET LAB ACTIVE GRID
# Zein Sadek

import multiprocessing
import concurrent.futures
import itertools
import numpy as np
import time
import serial
import serial.tools.list_ports
import random

def motor_init(port):
    ser = serial.Serial()
    ser.port = port
    ser.baudrate = 9600
    ser.bytesize = serial.EIGHTBITS
    ser.parity = serial.PARITY_NONE
    ser.stopbits = serial.STOPBITS_ONE
    ser.timeout = 0.1
    ser.xonxoff = False
    ser.rtscts = False
    ser.dsrdtr = False
    ser.writeTimeout = 0
    return ser

def send(ser, command):
    ser.write((command + '\r').encode())

motor_details = {  
    'M1': { 'COM': '/dev/tty.usbserial-FTVAH5JP0',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M2': { 'COM': '/dev/tty.usbserial-FTVAH5JP1',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M3': { 'COM': '/dev/tty.usbserial-FTVAH5JP2',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M4': { 'COM': '/dev/tty.usbserial-FTVAH5JP3',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M5': { 'COM': '/dev/tty.usbserial-FTVAGT6O0',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    # 'M6': { 'COM': '/dev/tty.usbserial-FTVAGT6O1',
    #         'old_speed': 1,
    #         'new_speed': 1,
    #         'direction': 1,
    #         'cruise': 0.5,
    #         'timer': 0},
    
    'M7': { 'COM': '/dev/tty.usbserial-FTVAGT6O2',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M8': { 'COM': '/dev/tty.usbserial-FTVAGT6O3',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M9': { 'COM': '/dev/tty.usbserial-FTXIX7OK0',
            'old_speed': 1,
            'new_speed': 1,
            'direction': 1,
            'cruise': 0.5,
            'timer': 0},
    
    'M10': { 'COM': '/dev/tty.usbserial-FTXIX7OK1', 
             'old_speed': 1,
             'new_speed': 1,
             'direction': 1,
             'cruise': 0.5,
             'timer': 0},
    
    'M11': { 'COM': '/dev/tty.usbserial-FTXIX7OK2', 
             'old_speed': 1,
             'new_speed': 1,
             'direction': 1,
             'cruise': 0.5,
             'timer': 0},
    
    'M12': { 'COM': '/dev/tty.usbserial-FTXIX7OK3', 
             'old_speed': 1,
             'new_speed': 1,
             'direction': 1,
             'cruise': 0.5,
             'timer': 0},
}


### INITIALIZE
# Gaussian noise
mean = 0            # Degrees
std = 25            # Degrees
freq = 2            # Hz
# Motors
velocity = 5        # Hz
steps2rev = 36000   # Steps / Revolution
steps2degree = steps2rev / 360

for motor in motor_details.keys():
    COM = motor_details[motor]['COM']
    motor_details[motor]['Serial'] = motor_init(COM)
    motor_details[motor]['Serial'].open()
    send(motor_details[motor]['Serial'], 'EG' + str(steps2rev))
    send(motor_details[motor]['Serial'], 'SP0')
    send(motor_details[motor]['Serial'], 'VE' + str(velocity))


try:
    while True:
        for motor in motor_details.keys():
            ser = motor_details[motor]['Serial']
            rand_pos = np.round(np.random.normal(loc = mean, scale = std, size = 1)[0], 2)
            rand_steps = int(np.ceil(rand_pos * steps2degree))

            send(ser, 'FP' + str(rand_steps))
            
        time.sleep(1/freq)

except KeyboardInterrupt:
    for motor in motor_details.keys():
        ser = motor_details[motor]['Serial']
        send(ser, 'ST')
        send(ser, 'VE1')
        send(ser, 'FP0')
