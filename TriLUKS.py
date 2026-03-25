import subprocess
import sys

startoption = ""
createdfile = ""
valid_big = ["t","g","m"]

while startoption.lower() != "e" and startoption.lower() != "d":
    print("=================================================")
    print("Note that Errors with LUKS will break this script")
    startoption = input("Encrypt or Decrypt? (E or D): ")

#sudo_pass = input("Please enter sudo password: ")
#subprocess.run(["sudo","cd","."])


if startoption.lower() == "e":
    filelocation = input("File path to LUKS Container: ")
    exit = False
    while not exit:
        filesize_big = input("Size Terabytes (T), Gigabytes (G), Megabytes (M): ")
        if filesize_big.lower() in valid_big:
            exit = True

    exit = False
    while not exit:
        exit2 = False
        while not exit2:
            try:
                filesize_small = int(input("How many: "))
                exit2 = True
            except NameError:
                print("Input a Valid number between 1 and 1023")
        if filesize_small > 0 and filesize_small < 1024:
            exit = True

    if filesize_big.lower() == "t" or filesize_big.lower() == "g":
        blocksize = 1024*1024*1024
        if filesize_big.lower() == "t":
            blockcount = 1024*filesize_small
        if filesize_big.lower() == "g":
            blockcount = filesize_small
    else:                                                         # Checks if filesize is less than a GB
        blocksize = 1024*1024
        blockcount = filesize_small
    subprocess.run(["sudo","dd","if=/dev/zero",f"of={filelocation}",f"bs={blocksize}",f"count={blockcount}"])

    subprocess.run(["sudo","cryptsetup","luksFormat",f"{filelocation}"])
    print("\nSudo for Filesystem")
    subprocess.run(["sudo","cryptsetup","open",f"{filelocation}","TriCrypt"])

    print("===================")
    print("Choose a Filesystem")
    print("1: ext4\n2: exFAT")
    while True:
        fsnumber=input(">")
        if fsnumber == "1" or fsnumber == "2":
            break
    if fsnumber == "1":
        subprocess.run(["sudo","mkfs.ext4","/dev/mapper/TriCrypt"])
    else:
        subprocess.run(["sudo","mkfs.exfat","/dev/mapper/TriCrypt"])
    subprocess.run(["sudo","cryptsetup","close","TriCrypt"])
    print("Container Successfully Created!")

elif startoption.lower() == "d":
    device = input("Location: ")
    blockname = input("Set block name: ")
#    mntpoint = input("Set mount point: ")
    subprocess.run(["sudo","cryptsetup","open",f"{device}",f"{blockname}"])
#    subprocess.run(["mount",f"dev/mapper/{blockname}",f"{mountpoint}"])
