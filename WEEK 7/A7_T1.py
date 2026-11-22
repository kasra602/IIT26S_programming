print("program starting.\nCollect positive integers.")
integerlist = []
while True:
    user_input = int(input("Insert positive integer(negative stops): "))
    if user_input > -1:
        integerlist.append(user_input)
    elif user_input < 0:
        print ("stopped collecting positive integers.")
        break

if len(integerlist) == 0:
    print("No integers to display.")
else:
    print("displaying", len(integerlist), "integers:")
    for i in range(len(integerlist)):
        print("index", integerlist.index(integerlist[i]), " => Ordinal", i+1, " => Integer", integerlist[i])
    print ("Program ending.")