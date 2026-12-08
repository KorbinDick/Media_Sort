#   USER CONFIG FILE
# This file is to be changed by the user to select files paths and script settiings

# When putting in input and output folder paths, make sure to keep the r in front of the string to avoid issues with backslashes in Windows paths
# For example: r"C:\Users\Username\Documents\input_folder"

# If sort_by_year is set to True, the script will create folders for each year between oldest_folder_year and newest_folder_year in the output folder path
# If sort_by_year is set to False, all files will be copied to the output folder path without any subfolders

# If debug_mode is set to True, the script will print additional information about the files being processed and will pause for 3 seconds after each file is copied
# This can be useful for troubleshooting or understanding the script's behavior


input_folder_path = r"C:\Users\Korbi\OneDrive\Desktop\Media_Sort\input_test"
output_folder_path = r"C:\Users\Korbi\OneDrive\Desktop\Media_Sort\output_test"
sort_by_year = True
oldest_folder_year = 2000
newest_folder_year = 2026
debug_mode = False