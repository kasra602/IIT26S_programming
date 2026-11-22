ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def loadConfig(filename, rotors):
    rotors.clear()
    reflector = ""
    filehandle = open(filename, "r", encoding="utf-8")
    while True:
        line = filehandle.readline()
        if len(line) == 0:
            break
        clean_line = line.strip()
        if len(clean_line) > 0:
            parts = clean_line.split(":")
            label = parts[0].strip()
            wiring = parts[1].strip()
            if label.startswith("Rotor"):
                rotors.append(wiring)
            elif label == "Reflector":
                reflector = wiring
    filehandle.close()
    return reflector

def spinWheels(positions):
    positions[0] = (positions[0] + 1) % 26
    if positions[0] == 0:
        positions[1] = (positions[1] + 1) % 26
        if positions[1] == 0:
            positions[2] = (positions[2] + 1) % 26
    return None

def scrambleLetter(letter, rotors, positions, reflector):
    spinWheels(positions)
    spot = ALPHABET.index(letter)

    for i in range(3):
        shifted = (spot + positions[i]) % 26
        wired_char = rotors[i][shifted]
        spot = (ALPHABET.index(wired_char) - positions[i]) % 26

    reflected = reflector[spot]
    spot = ALPHABET.index(reflected)

    for i in range(2, -1, -1):
        shifted = (spot + positions[i]) % 26
        target_char = ALPHABET[shifted]
        rotor_spot = rotors[i].index(target_char)
        spot = (rotor_spot - positions[i]) % 26

    return ALPHABET[spot]

def main():
    rotors = []
    config_name = input("Insert config (filename): ")
    reflector = loadConfig(config_name, rotors)

    plugs = input("Insert plugs (y/n)?: ")
    if plugs.lower() == "y":
        print("Plugboard skipped.")
    else:
        print("No extra plugs inserted.")
    print("Enigma initialized.\n")

    while True:
        text_row = input("Insert row (empty stops): ")
        if len(text_row) == 0:
            break
        positions = [0, 0, 0]
        output_word = ""
        big_row = text_row.upper()
        for i in range(len(big_row)):
            ch = big_row[i]
            if ch >= "A" and ch <= "Z":
                lit_char = scrambleLetter(ch, rotors, positions, reflector)
                print('Character "' + ch + '" illuminated as "' + lit_char + '"')
                output_word += lit_char
            else:
                output_word += ch
        print('Converted row - "' + output_word + '".\n')

    rotors.clear()
    print("Enigma closing.")
    return None

main()