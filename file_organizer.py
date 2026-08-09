import os
import shutil
import sys

script_name = os.path.basename(__file__)
def organize_files():
    print("File Organizer started")


    if len(sys.argv) < 2:
        print(f'Usage: python {script_name} <folder_path>')
        sys.exit(1)
    else:
        target_dir = sys.argv[1]
        script_dir = os.path.dirname(os.path.abspath(__file__))
        target_dir_abs = os.path.abspath(target_dir)
        try:
            files = os.listdir(target_dir)
        except FileNotFoundError:
            print(f'Error: folder "{target_dir}" not found.')
            sys.exit(1)
            
        if target_dir_abs == script_dir:
            print("Refusing to run inside the script's own folder — choose a different target folder.")
            sys.exit(1)

    counter = 0
    for file in files:
        full_path = os.path.join(target_dir, file)
        if file != script_name and os.path.isfile(full_path):
            counter += 1
    
    print(f"This will organize {counter} files in {target_dir}")
    confirm = input("Continue? (y/n): ")
    if confirm != "y":
        print("Cancelled.")
        sys.exit(0)
    for file in files:
        if file == script_name:
            continue
        
        full_path = os.path.join(target_dir, file)
        
        if os.path.isfile(full_path):
            name, extension = os.path.splitext(file)

            if extension == "":
                folder_name = "no_extension"
            else:
                folder_name = extension[1:]
            
            folder_path = os.path.join(target_dir, folder_name)
            os.makedirs(folder_path, exist_ok=True)

            destination_path = os.path.join(folder_path, file)

            dup_counter = 1
            renamed = False

            while os.path.exists(destination_path):
                renamed = True
                new_name = f"{name}({dup_counter}){extension}"
                destination_path = os.path.join(folder_path, new_name)
                dup_counter += 1

            shutil.move(full_path, destination_path)

            if renamed:
                final_name = os.path.basename(destination_path)
                print(f"'{file}' name already exists, renamed to {final_name} and moved to {folder_name}")
            else:
                print(f"Moved {file} to {folder_name}")

if __name__ == "__main__":
    organize_files()