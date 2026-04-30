import os
import shutil

path = input("Enter Path: ")
files = os.listdir(path)

# folder names to hold each extension
file_extensions = {
    'pdf': 'PDFs',
    'png': 'Images',
    'jpg': 'Images',
    'jpeg': 'Images',
    'gif': 'Images',
    'doc': 'Documents',
    'docx': 'Documents',
    'txt': 'Documents',
    'csv': 'Data',
    'xlsx': 'Data',
    'zip': 'Archives',
    'rar': 'Archives',
    'exe': 'Executables',
    'mp3': 'Music',
    'wav': 'Music',
    'mp4': 'Videos',
    'avi': 'Videos',
    'flv': 'Videos',
    'wmv': 'Videos'
}

for files in files:
    name, extention = os.path.splitext(files)
    extention = extention[1:]
    
    for file_extension in file_extensions:
        if extention == file_extension:
            shutil.move(path + "/" + files, file_extensions[file_extension] + files)
        

    
    