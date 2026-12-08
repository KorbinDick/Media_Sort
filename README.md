#################################################################################################################

README

#################################################################################################################

This script is intended to sort media such either by year or by filtering out non-media types of files.

The media types that are collected and sorted by this script are as follows:

(.JPG, .JPEG, .PNG, .CR2, .MOV, .MP4, .AVI, .MTS, .3GP, .WAV, .WMA, .M4A)


Required Python Version: Python 3.14.4

For setting up this script, please setup either a virtual environment (venv) with the following python modules:

ExifRead==3.5.1
keyboard==0.13.5
pillow==13.0.0


This can be done by following the instructions below:

At the path of the script, run the following commands via terminal:


.../Video-Image-Sort$ python3 -m venv venv

.../Video-Image-Sort$ source /venv/bin/activate

.../Video-Image-Sort$ pip install -r required_modules.txt


After the required modules are installed, the config.py file can be edited to change the input path and output path,
(everything in the input path with be COPIED without change to the output path), and to select whether the output path
gets sorted by the year range listed in config.py. Debug mode will output more information for files that fail to get
copied to their new intended path. An example would be a .JPG that has no exif data would not be able to be put into a 
newly created path output_path/year due to not having a created date associated in the metadata. This .JPG would then be put into
/log 


To edit the config.py, use a text editor to change the file as needed:

ex. nano config.py


To run the script and sort the input path media to the output path, run:

python3 Video-Image-Sorter.py 






