import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"

def hashpassword(password):
    hashed = hashlib.md5(password.encode("utf-8")).hexdigest()
    return hashed

def readusers():
    users = []
    try:
        filehandle = open(CREDENTIALS_FILE, "r", encoding="utf-8")
        while True:
            line = filehandle.readline()
            if len(line) == 0:
                break
            clean_line = line.strip()
            if len(clean_line) > 0:
                users.append(clean_line)
        filehandle.close()
    except FileNotFoundError:
        pass
    return users

def register(PUsername, PPassword):
    users = readusers()
    user_id = len(users)
    hashed_pw = hashpassword(PPassword)
    row = str(user_id) + DELIMITER + PUsername + DELIMITER + hashed_pw + "\n"
    filehandle = open(CREDENTIALS_FILE, "a", encoding="utf-8")
    filehandle.write(row)
    filehandle.close()
    return None

def login(PUsername, PPassword):
    hashed_pw = hashpassword(PPassword)
    users = readusers()
    for i in range(len(users)):
        parts = users[i].split(DELIMITER)
        if parts[1] == PUsername and parts[2] == hashed_pw:
            return True
    return False

def viewProfile(PUsername):
    users = readusers()
    for i in range(len(users)):
        parts = users[i].split(DELIMITER)
        if parts[1] == PUsername:
            return parts
    return []

def change_password(PUsername, PNewPassword):
    new_hashed = hashpassword(PNewPassword)
    users = readusers()
    filehandle = open(CREDENTIALS_FILE, "w", encoding="utf-8")
    for i in range(len(users)):
        parts = users[i].split(DELIMITER)
        if parts[1] == PUsername:
            row = parts[0] + DELIMITER + parts[1] + DELIMITER + new_hashed + "\n"
            filehandle.write(row)
        else:
            filehandle.write(users[i] + "\n")
    filehandle.close()
    return None