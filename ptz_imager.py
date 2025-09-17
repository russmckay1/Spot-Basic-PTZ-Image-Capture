from spot_robot_utils import *
import sys
import os
import shutil
import glob
import paho.mqtt.client as mqtt

# Process
# =======
# 1) Capture image (wait for latest.jpg to arrive in images directory)
# 2) Edit size of image to 24 * 23 CM
# 3) Convert image to grey
# 4) Save image as with file name of  meter.jpg

# Import libraries
import cv2
import numpy as np
import time
import os
import shutil
while True:
    message =""
    broker_url = "192.168.2.108"
    broker_port = 1883

    def on_connect(client, userdata, flags, rc):
        print ("Connected to local broker")

    def on_message(client,userdata,message):
        print("Message received: "+ message.payload.decode())
        message = message.payload.decode()
        if "capture" in message:
            print ("Image Capture in progress.....")
            client.disconnect()
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(broker_url, broker_port)

    client.subscribe("capture", qos=1)
    client.loop_forever()
 # Credentials
user = "russ"
pswd = "12D0ct0r012rmck01"
#   spot_ip = "192.168.80.3"
spot_ip = "192.168.2.102"
spot_name = "masie"

print ("out of loop.....")
# Create Robot Object
with suppress_stdout():
  spot = Spot(spot_name, spot_ip, user, pswd)

# Take PTZ image(s)
#   while(True):
#       inp = input("Take Photo (Y/N): ")
#       if inp == "Y" or inp == "y":
spot.take_photo_new()
print ("Taking Photo")
# Rename latest jpg to gauge.jpg
# First, clean the images directory - remove latest.jpg, but check that it exis$


# First, clean the images directory - remove latest.jpg, but check that it exis$
path = "/Users/russmckay/Downloads/Analog_Gauge_Images_Reader-main2/images/latest.jpg"
if os.path.exists("images/latest.jpg"):
    os.remove("images/latest.jpg")
else:
    print("The file does not exist")

# Next, look for a jpg image - there should be one creted using the spot.ta$
images = [f for f in os.listdir() if '.jpg' in f.lower()]

# Next, move the image into the images directory
for image in images:
        print (image)
        new_path = 'images/' + image
        shutil.move(image, new_path)

# Now change the file name of the latest (should be the only) file to lates$
        list_of_files = glob.glob('images/*.jpg')
        latest_file = max(list_of_files, key=os.path.getctime)
        print(latest_file)
        os.rename(latest_file, '/Users/russmckay/Downloads/Analog_Gauge_Images_Reader-main2/images/latest.jpg')



    # Next, look for a jpg image - there should be one creted using the spot.ta$
        images = [f for f in os.listdir() if '.jpg' in f.lower()]

    # Next, move the image into the images directory
        for image in images:
            print (image)
            new_path = '/Users/russmckay/Downloads/Analog_Gauge_Images_Reader-main2/images/' + image
            shutil.move(image, new_path)

    # Now change the file name of the latest (should be the only) file to lates$
            list_of_files = glob.glob('images/*.jpg')
            latest_file = max(list_of_files, key=os.path.getctime)
            print(latest_file)
            os.rename(latest_file, '/Users/russmckay/Downloads/Analog_Gauge_Images_Reader-main2/images/latest.jpg')

    # Notify that picture captured
            def on_publish(client,userdata,result):             #create functio$
                print("data published \n")
                pass
            client1= mqtt.Client("control1")                           #create $
            client1.on_publish = on_publish                          #assign fu$
            client1.connect(broker_url,broker_port)
            ret= client1.publish("capture","Image Saved")


#        elif inp == "N" or inp == "n":
#           sys.exit()
#      else:
#          pass
