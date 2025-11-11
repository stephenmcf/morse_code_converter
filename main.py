# Python program to translate from english to morse code and morse code to english

#dictonary representing morse code chart.
MORSE_CODE_DICT = { 'A':'.-', 'B':'-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                    '7':'--...', '8':'---..', '9':'----.',
                    '0':'-----', ', ':'--..--', '.':'.-.-.-',
                    '?':'..--..', '/':'-..-.', '-':'-....-',
                    '(':'-.--.', ')':'-.--.-'}

def encode(text):
    """
    Encode function to loop through text input parameter 'text' and create encoded text variable by adding corresponding morse code.
    Each letter then has a space added, to make morse code readable and / added after end of every word.

    :param text: text to be encoded into morse code, user input and capitalised to match MORSE_CODE_DICT

    Returns : prints encoded_text variable
    """
    encoded_text = ""
    for letter in text:
        if letter != " ":
            encoded_text += MORSE_CODE_DICT[letter]
            encoded_text += " "
        else:
            encoded_text += "/"

    print(f"\nYour encoded text is:\n{encoded_text}\n\n")

def decode(text):
    """
    Decode function to loop through text input parameter 'text' and create decode_text variable by adding corresponding letter that match morse code inputted.
    loop checks for space if not found adds characters to part_text variable when next character is a space then finds the letter in MORSE_CODE_DICT matching the morse code in part_text.

    :param text: morse code to be decoded into text

    Returns : prints decoded_text variable
    """
    decoded_text = ""
    part_text = ""
    for letter in text:
        if letter == " " and letter != "/" and part_text != "":
            decoded_text += list(MORSE_CODE_DICT.keys())[list(MORSE_CODE_DICT.values()).index(part_text)]
        elif letter == "/":
            decoded_text += " "
        part_text += letter
        if letter == " " or letter == "/":
            part_text = ""

    print(f"\nYour decoded text is:\n{decoded_text}\n\n")

def main():
    """
    Function to run user input and to be repeated using while loop until used enters exit into input.
    uppercases input to stop input case sensitivity.

    Returns : runs encode or decode function or exits program based on input.
    """
    # Prints welcome on Run
    print("Welcome to the Morse Code Converter\n")

    while True:

        action = input("Would you like to encode or decode or exit?\n").upper()
        input_msg=""
        if action == "DECODE" :
            input_msg = "Please enter below the morse code with spaces between each letter and / between each word you want to decode\n"
        elif action == "ENCODE" :
            input_msg = "Please enter the text that you want to encode using morse code."
        elif action == "EXIT":
            return False
        else:
            print("Incorrect action entered.")
            return True
        text = input(f"\n\n{input_msg}\n").upper()
        if action == "ENCODE":
            encode(text)
        elif action == "DECODE":
            decode(text+" ")

if __name__ == "__main__" :
    main()
