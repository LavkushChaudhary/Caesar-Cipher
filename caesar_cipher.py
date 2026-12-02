print('''
 ██████╗ █████╗ ███████╗███████╗ █████╗ ██████╗
██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗██╔══██╗
██║     ███████║█████╗  ███████╗███████║██████╔╝
██║     ██╔══██║██╔══╝  ╚════██║██╔══██║██╔══██╗
╚██████╗██║  ██║███████╗███████║██║  ██║██║  ██║
 ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝

 ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗
██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗
██║     ██║██████╔╝███████║█████╗  ██████╔╝
██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗
╚██████╗██║██║     ██║  ██║███████╗██║  ██║
 ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝''')

alphabets = ["a", "b", "c", "d", "e", "f", "g","h", "i", "j", "k", "l", "m", "n","o", "p", "q", "r", "s", "t", "u","v", "w", "x", "y", "z"]

def encrypt():
    encrypted_message = ''
    for char in message:
        if char in alphabets:
            encrypted_index = alphabets.index(char) + shift
            encrypted_index %= 26

            encrypted_char = alphabets[encrypted_index]
            encrypted_message += encrypted_char
        else:
            encrypted_message += char

    print(f"Here's you encoded message result: {encrypted_message}\n\n")

def decrypt():
    decrypted_message = ''
    for char in message:
        if char in alphabets:
            decrypted_index = alphabets.index(char) - shift
            decrypted_index %= 26

            decrypted_char = alphabets[decrypted_index]
            decrypted_message += decrypted_char
        else:
            decrypted_message += char

    print(f"Here's you decoded message result: {decrypted_message}\n\n")


while True:

    mode = input("Type 'encode' to encrypt, type 'decode' to decrypt : ").lower()

    message = input("Type your message\n").lower()
    shift = int(input("Type the shift number : "))

    if mode == "encode":
        encrypt()
    elif mode == "decode":
        decrypt()
    else:
        print("Enter a valid option (encode or decode).")

    choice = input("Type 'continue' to use again, otherwise type 'exit': ").lower()

    if choice == "exit":
        break
    elif choice != "continue" and choice != "exit":
        print("Enter a valid choice (continue or exit).")

