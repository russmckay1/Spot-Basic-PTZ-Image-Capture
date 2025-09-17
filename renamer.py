#Find the latest file in directory and rename it to latest.jpg
#Drop a jpg file into /users/russ/collector_folder then run this script
#Run the script with python /users/

import os
import glob

list_of_files = glob.glob('/users/russ/collector_folder/*') # * means all if need specific format then *.csv
latest_file = max(list_of_files, key=os.path.getctime)
print(latest_file)

# Source file path
source = latest_file
 
# destination file path
dest = '/users/russ/detector_folder/latest.jpg'
 
 
# Now rename the source path
# to destination path
# using os.rename() method
os.rename(source, dest)
print("Source path renamed to destination path successfully.")
