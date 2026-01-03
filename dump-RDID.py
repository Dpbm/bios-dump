from typing import Tuple
from time import sleep

import RPi.GPIO as GPIO

from definitions import *

def dump() -> Tuple[int,int]:
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(SCLK, GPIO.OUT)
    GPIO.setup(CS, GPIO.OUT)
    GPIO.setup(SI, GPIO.OUT)
    GPIO.setup(SO, GPIO.IN)

    cycles = 0
    bin_command = bin(COMMAND_RDID)[2:].zfill(8)
    manu = ""
    dev = ""
    
    GPIO.output(CS,GPIO.LOW)
    GPIO.output(SCLK, GPIO.LOW) 

    while cycles <= 31:

        if(cycles < 7):
            bit = int(bin_command[cycles])
            GPIO.output(SI, bit)
            GPIO.output(SCLK, GPIO.HIGH) 
            GPIO.output(SCLK, GPIO.LOW) 
        elif(cycles == 7):
            bit = int(bin_command[7])
            GPIO.output(SI, bit)
            GPIO.output(SCLK, GPIO.HIGH) 
        elif(cycles <= 15):
            GPIO.output(SCLK, GPIO.LOW) 
            manu +=  str(int(GPIO.input(SO)))
            GPIO.output(SCLK, GPIO.HIGH) 
        else:
            GPIO.output(SCLK, GPIO.LOW) 
            dev += str(int(GPIO.input(SO)))
            GPIO.output(SCLK, GPIO.HIGH) 

        cycles += 1

    GPIO.output(SCLK, GPIO.LOW) 
    GPIO.output(CS,GPIO.HIGH)
    GPIO.cleanup()

    return (int(manu,2),int(dev,2))


if __name__ == "__main__":
    print("Dumping device info...")

    while True:
        try:
            manu,dev = dump()
            assert manu^0xC2 == 0, "Invalid manufacture ID"
            assert dev^0x2014 == 0, "Invalid device ID"
            print("Manufacture ID: ",hex(manu))
            print("Device ID: ",hex(dev))
            break
        except Exception as error:
            print("Trying again... ", error)
            continue
        




