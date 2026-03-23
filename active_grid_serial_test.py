import time
import serial
import glob
import serial.tools.list_ports



def motor_init():
    ser = serial.Serial()
    ser.port = '/dev/tty.usbserial-FTVAH5JP0'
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

ser = motor_init()
ser.open()

def send(ser, command):
    ser.write((command + '\r').encode())


send(ser, 'SP0')
send(ser, 'DL1')
send(ser, 'JS1')
send(ser, 'CJ')
send(ser, 'CS1')

stop_signal = input('Hit "x" key to stop Active Grid\n')

if stop_signal == 'x':
    #send(ser, 'CS0')
    send(ser, 'ST')
    # #time.sleep(2)
    send(ser, 'VE0.1')
    send(ser, 'SH1L')
else:
    pass
