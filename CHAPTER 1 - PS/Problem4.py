# Write a python program to print the contents of a directory using the os module. Search
# online for the function which does that

import os

# Select the directory whose content you want to list
directory_path = r'D:\PYTHON COURSE\CHAPTER - 1'
# / represents the root directory on Linux/macOS 
# The r makes it a raw string, so Windows backslashes are handled correctly.

# Use the os module to list the directory content
contents = os.listdir(directory_path)

# Print the contents of the directory
print(contents)

'''# This program uses the os module to work with files and folders. First, we import the os module so we can use its functions. Then, we create a variable called directory_path and store the location of the folder we want to check. Next, we use the os.listdir() function to get the names of all files and folders inside that directory and store them in the contents variable. Finally, we use print() to display all the contents on the screen.'''


# complete code without comments:

import os
directory_path = r'D:\PYTHON COURSE\CHAPTER - 1'
contents = os.listdir(directory_path)
print(contents)