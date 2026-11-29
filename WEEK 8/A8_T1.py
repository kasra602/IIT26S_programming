import time
print ("Program Starting.")
def settime():
    setter = float(input("Insert pause duration (s): "))
    timer = 0 + setter
    return timer

def starter(timer = 0):
    option = input("\nOptions:\n1 - Set pause duration\n2 - Activate pause\n0 - Exit\nYour choice: ")
    if option == "1":
        starter(settime())
    elif option == "2":
        if timer > 0:
            print ("pausing for", timer, "seconds.")
            time.sleep(timer)
            print("Unpaused.")
            starter()
        else:
            print("Pause is not set.\nSet pause first.")
            starter()
    elif option == "0":
        print ("Exiting progeam\n\nProgeam ending.")
    else:
        print("Unknown option!")
        starter()

starter()