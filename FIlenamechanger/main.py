import os
from time import sleep

newfilename = ""

def inputverification(path):
    illegal_chars = []

    if path.count(" ") != 1:
        return "Invalid Input"
    path = path.split(" ")

    if os.path.exists(path[0]):
        newfilename = path[1]
        path = path[0]
    elif os.path.exists(path[1]):
        newfilename = path[0]
        path = path[1]
    else:
        return "Invalid Path"
    if newfilename == "":
        return "Invalid Filename"
    for char in newfilename:
        if char in R'\ / : * ? " < > |':
            illegal_chars.append(char)
    if len(illegal_chars) > 0:
        return f"Filename contains {len(illegal_chars)} illegal characters", illegal_chars

    return path, newfilename

def main():
    user_input = str(input("Input path and New filename:\t"))
    if user_input.lower() == "exit":
        print("Exiting...")
        sleep(2)
        exit()
    output = inputverification(user_input)
    if len(output) != 2:
        print(output)
        return
    path, newfilename = output


    choice = input(f"Are you sure you wish to rename each file in this directory to {newfilename}?\n\tY/N")
    match choice.lower():
        case "y":
            for file in os.listdir(path):
                i = 0
                extension = file.split(".")[-1]
                file = os.path.join(path, file)
                if os.path.exists(file):
                    for extra_files in os.listdir(path):
                        if extra_files.startswith(newfilename):
                            i = i + 1
                    os.rename(file, os.path.join(path, newfilename + str(i) + "." + extension))
                else:
                    os.rename(file, os.path.join(path, newfilename + "." + extension))
        case "n":
            return
        case _:
            print("Invalid choice cancelling")
            return


if __name__ == '__main__':
    while True:
        main()