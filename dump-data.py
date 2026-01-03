from array import array
from time import sleep

import RPi.GPIO as GPIO


from definitions import * 

if __name__ == "__main__":
    print("Dumping data...")
    
    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(SCLK, GPIO.OUT)
    GPIO.setup(CS, GPIO.OUT)
    GPIO.setup(SI, GPIO.OUT)
    GPIO.setup(SO, GPIO.IN)

    cycles = 0

    bin_command = bin(COMMAND_READ)[2:].zfill(8)

    current_address = BASE_ADDRESS
    bin_base_address = bin(BASE_ADDRESS)[2:].zfill(24)
    
    bin_array = array('B')
    byte_buffer = ""
    data_read_bits = 0
    
    GPIO.output(CS,GPIO.LOW)
    GPIO.output(SCLK, GPIO.LOW) 

    while current_address < MAX_ADDRESS:
        if(cycles <= 7):
            bit = int(bin_command[cycles])
            GPIO.output(SI, bit)
            GPIO.output(SCLK, GPIO.HIGH) 
            GPIO.output(SCLK, GPIO.LOW) 
        elif(cycles < 31):
            bit = int(bin_base_address[cycles-7])
            GPIO.output(SI, bit)
            GPIO.output(SCLK, GPIO.HIGH) 
            GPIO.output(SCLK, GPIO.LOW) 
        elif(cycles == 31):
            bit = int(bin_base_address[-1])
            GPIO.output(SCLK, GPIO.HIGH) 
        else:
            GPIO.output(SCLK, GPIO.LOW) 
            sleep(0.0001)
            byte_buffer += str(int(GPIO.input(SO)))
            sleep(0.0001)
            GPIO.output(SCLK, GPIO.HIGH) 
            data_read_bits += 1

            if(data_read_bits == 7):
                print("Current address: ", hex(current_address))
                data_read_bits = 0
                current_address += 1
                bin_array.append(int(byte_buffer,2))
                byte_buffer = ""

        cycles += 1

    GPIO.output(SCLK, GPIO.LOW) 
    GPIO.output(CS,GPIO.HIGH)
    GPIO.cleanup()


    with open("dump.bin", "wb") as file:
        file.write(bin_array.tobytes())
