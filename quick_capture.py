from spot_robot_utils import *
import sys
print ("Hello");

# Credentials
user = "russ"
pswd = "12D0ct0r012rmck01"
# spot_ip = "172.30.28.201"
spot_ip = "192.168.80.3"
spot_name = "Spot"

# Create Robot Object
with suppress_stdout():
    spot = Spot(spot_name, spot_ip, user, pswd)

# Take PTZ image(s)
while(True):
    print ("Waiting");
    inp = input("Take Photo (Y/N): ")
    if inp == "Y" or inp == "y":
        spot.take_photo_new()
    elif inp == "N" or inp == "n":
        sys.exit()
    else:
        pass
