import subprocess
print("Welcome To TEMU PACMAN WRAPPER\n")
print("OPTIONS : 1 UPDATE SYSTEM : 2 Install A Package\n")
choose_option = input("CHOOSE OPTION : ")
if choose_option == "1":
    subprocess.run("sudo pacman -Syu",shell=True)
    print("System Updated")
elif choose_option == "2":
    choose_package = input("Choose Package NAME : ")
    subprocess.run(f"sudo pacman -S {choose_package}", shell=True)
else:
    print("COMMAND OR PACKAGE NOT FOUND")
