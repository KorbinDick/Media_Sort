#################################################################################################################
#   Video-Image-Sorter
#   Given a path of a folder that holds disorganzied pictures/videos, this 
#   script will scan all content of the directory and subdirectories, extract
#   the creation data of each piece of media, and then create folders based on 
#   the data etxracted, grouped by month and year
#
#
#
#################################################################################################################



#################################################################################################################
#   Explanation of imports/modules:
# pathlib -> represents paths as objects, instead of strings like usually done in other modules
# reference: https://docs.python.org/3/library/pathlib.html

# PIL -> for image processing, inspecting metadata on .jpg/jpeg/png files
# reference: https://pillow.readthedocs.io/en/stable/

# datetime -> for working with dates and times, formatting, and extracting date information from files
# reference: https://docs.python.org/3/library/datetime.html

# sys -> for interacting with the Python interpreter, used for exiting the script if error
# reference : https://docs.python.org/3/library/sys.html

# shutil -> operations for files and collection of files, copying files
# reference : https://docs.python.org/3/library/shutil.html

# keyboard -> used for exiting the script by hitting ESC, if need be
# reference : https://pypi.org/project/keyboard/

# os -> provides ways to interact with file paths
# reference : https://docs.python.org/3/library/os.html

# time -> used to effectively pause the script for a matter of time
# reference : https://docs.python.org/3/library/time.html

# exifread -> for interacting with digital images, extracting exif metadata
# reference : https://pypi.org/project/ExifRead/
#
# Other references:
# https://stackoverflow.com/questions/237079/how-do-i-get-file-creation-and-modification-date-times
# EXIF (Exchangeable Image File Format)



#################################################################################################################
#   Python Modules:
from pathlib import Path
from PIL import Image
import datetime
import sys
import shutil
import keyboard
import os
import time
import exifread

import config


#################################################################################################################
#   USER ADJUSTABLE VARIABLES   
input_folder_path = Path(config.input_folder_path)
output_folder_path = Path(config.output_folder_path)


#################################################################################################################
#   MAIN SCRIPT 
months = {"January": 1, "February": 2, "March": 3, "April": 4, "May": 5, "June": 6, "July": 7, "August": 8, "September": 9, "October": 10, "November": 11, "December": 12}
non_image_folder = output_folder_path / "non_image"
log_folder = output_folder_path / "log"
exit_keys = ['esc']
system_jpg = False



def confirm_action(prompt):
    valid_responses = {"yes": True, "y": True, "no": False, "n": False}
    prompt_suffix = " [Y/n]: "

    while True:
        user_input = input(prompt + prompt_suffix).strip().lower()
        if user_input == "":
            return True
        if user_input in valid_responses:
            return valid_responses[user_input]
        print("Invalid input. Please enter 'y' or 'n'")

def user_interrupt(key):
    if key == keyboard.Key.esc:
        print("\nUSER EXIT, SCRIPT HAS BEEN ABORTED.")
        os._exit(0) 





if input_folder_path.exists() and input_folder_path.is_dir():

    if confirm_action(f"Do you want to create/copy content to path {output_folder_path}?"):
        output_folder_path.mkdir(parents=True, exist_ok=True)
        if config.sort_by_year:
            for i in range(config.newest_folder_year - config.oldest_folder_year + 1):
                year = config.oldest_folder_year + i
                if config.sort_by_month:
                    for month in months:
                        month_folder_path = output_folder_path / str(year) / str(month)
                        month_folder_path.mkdir(parents=True, exist_ok=True)
                        print(f"Created directory: {month_folder_path}")
                else:
                    year_folder_path = output_folder_path / str(year)
                    year_folder_path.mkdir(parents=True, exist_ok=True)
                    print(f"Created directory: {year_folder_path}")
             
        non_image_folder.mkdir(parents=True, exist_ok=True)
        log_folder.mkdir(parents=True, exist_ok=True)
    else:
        print(f"Script has been aborted and will not create folders or copy content to path {output_folder_path}")
        sys.exit(1)

    print(f"\nScanning folder and subfolders: {input_folder_path}\n")

    for file_path in input_folder_path.rglob("*"):
        if not file_path.is_file():
            continue

        if any(keyboard.is_pressed(key) for key in exit_keys):
            print("\nUSER EXIT. SCRIPT ABORTED. POO.")
            sys.exit(0)

        try:
            file_extension = file_path.suffix.lower()
            print(file_extension)
                    
            if file_extension in (".jpg", ".jpeg", ".png", ".cr2"):
                
                with Image.open(file_path) as img:
                    date_taken = None
                                
                    if file_extension in (".jpg", ".jpeg"):
                        exif_data = img._getexif()
                        if exif_data is not None:
                            date_taken = exif_data.get(36867)
                        if date_taken is None:
                            mod_time = os.path.getmtime(file_path)
                            date_taken = datetime.datetime.fromtimestamp(mod_time)
                            system_jpg = True
                    elif file_extension == ".png":
                        info = img.info
                        date_taken = info.get("Creation Time") or info.get("date:create")
                    elif file_extension == ".cr2":
                        with open(file_path, "rb") as f:
                            tags = exifread.process_file(f, stop_tag="EXIF DateTimeOriginal")
                            if "EXIF DateTimeOriginal" in tags:
                                date_taken = str(tags["EXIF DateTimeOriginal"])

                    
                    if system_jpg:
                        if config.sort_by_year:
                            image_year = date_taken.strftime("%Y")
                        if config.sort_by_month:
                            image_month = date_taken.strftime("%m")
                        system_jpg = False
                    else:
                        if config.sort_by_year:
                            image_year = date_taken.split(":")[0]
                        if config.sort_by_month:
                            image_month = date_taken.split(":")[1]

                    if config.sort_by_year:
                        base_path = output_folder_path / image_year
                    elif config.sort_by_month:
                        base_path = output_folder_path / image_year / list(months.keys())[int(image_month)-1]
                    else:
                        base_path = output_folder_path
                        
                    name_suffix = f"{file_path.stem}{file_path.suffix}"
                    goal_path = base_path / name_suffix
                    copies = 1
                    while goal_path.exists():
                        copy_add = f"_copy{copies}"
                        goal_path = base_path / f"{file_path.stem}{copy_add}{file_path.suffix}"
                        copies += 1
                    print(f"[IMAGE] {file_path.relative_to(input_folder_path)}\nDate Taken: {date_taken}\nCopying file to: {goal_path}\n")
                    shutil.copy(file_path, goal_path)
                        
            elif file_extension in (".mov", ".mp4", ".avi", ".mts", ".3gp", ".wav", ".wma", ".m4a"):
                date_taken = datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
                if config.sort_by_year:
                    video_year = date_taken.strftime("%Y")
                    base_path = output_folder_path / video_year
                elif config.sort_by_month:
                    video_year = date_taken.strftime("%Y")
                    video_month = date_taken.strftime("%m")
                    base_path = output_folder_path / video_year / list(months.keys())[int(video_month)-1]
                else:
                    base_path = output_folder_path
                    
                name_suffix = f"{file_path.stem}{file_path.suffix}"
                goal_path = base_path / name_suffix
                copies = 1
                while goal_path.exists():
                    if copies == 1:
                        copy_add = f" - Copy"
                    else:
                        copy_add = f" - Copy ({copies})"
                    goal_path = base_path / f"{file_path.stem}{copy_add}{file_path.suffix}"
                    copies += 1
                    print(f"[VIDEO] {file_path.relative_to(input_folder_path)}\nDate Taken: {date_taken}\nCopying file to: {goal_path}\n")
                shutil.copy(file_path, goal_path)
                        
            
            else:
                print(f"[OTHER] {file_path.relative_to(input_folder_path)}")
                name_suffix = f"{file_path.stem}{file_path.suffix}"
                goal_path = non_image_folder / name_suffix
                copies = 1
                while goal_path.exists():
                    if copies == 1:
                        copy_add = f" - Copy"
                    else:
                        copy_add = f" - Copy ({copies})"
                    goal_path = non_image_folder / f"{file_path.stem}{copy_add}{file_path.suffix}"
                    copies += 1
                print(f"Copying file to: {goal_path}\n")
                shutil.copy(file_path, goal_path)
            
        except Exception:
            print(f"***FAILED to be sorted: {file_path}")
            goal_path = log_folder / file_path
            copies = 1
            while goal_path.exists():
                if copies == 1:
                    copy_add = f" - Copy"
                else:
                    copy_add = f" - Copy ({copies})"
                copies += 1
            goal_path = log_folder / f"{file_path.stem}{copy_add}{file_path.suffix}"
            print(f"Putting failed content into log folder: {goal_path}\n")
            shutil.copy(file_path, goal_path)
            if config.debug_mode:
                time.sleep(3)

        
    print("*" * 150)
    print("SORTING HAS BEEN COMPLETED. SEE DESTINATION FOLDER FOR RESULTS AND LOG FOLDER FOR POTENTIAL ERRORS.")
    print("*" * 150)

else:
    print(f"CHECK INPUT PATH. IT DOES NOT EXIST OR IS NOT A DIRECTORY. ERROR IN {input_folder_path}")
    sys.exit(1)


#################################################################################################################
