import os
import base64


def get_operation():
    return input("Would you like to encrypt (e) or decrypt (d)? ").lower()


def get_message():
    return input("Please enter the message you would like to encrypt: ")


def get_key_name():
    new = input("Would you like to create a new key or use an existing one (y/n)? ").lower() == "y"
    key_name = input("Enter the name of the key you would like to use: ")

    if new:
        ###################################################################################################
        # TASK: enter the vault command for creating a key with the specified name (use type aes256-gcm96 #
        ###################################################################################################
        os.system("vault create key command here")

    return key_name


def encrypt(plaintext, key_name):
    # vault expects the data to be stored in base64 format.
    base64_plaintext = r'{}'.format(base64.b64encode(bytes(plaintext, 'utf-8')))[2:-1]

    #################################################################################################################
    # TASK: enter the vault command for encrypting the data stored in base64_plaintext using the key named key_name #
    #################################################################################################################
    os.system("vault encrypt command here")


def decrypt(ciphertext, key_name):
    ###########################################################################################################
    # TASK: enter the vault command for encrypting the data stored in ciphertext using the key named key_name #
    ###########################################################################################################
    os.system("vault decrypt command here")

    # vault returns the unencrypted result in base64 format, this will decode it.
    base64_plaintext = input("Copy the base 64 result here: ")
    result = base64.b64decode(base64_plaintext)
    print(result)


########################################################################
# TASK: complete the main function by using the functions listed above #
########################################################################
def main():
    # using a function defined above, write the statement to determine whether the user wants to encrypt or decrypt data. Store it in a variable
    operation = get_operation()
    # using a function defined above, write the statement to get the message the user wants to encrypt/decrpyt. Store it in a variable
    message = get_message()
    # using a function defined above, write the statement to get the name of the key the user would like to use. Store it in a variable
    Key_name = get_key_name()
    # if the user would like to encrypt, use the encrypt function to encrypt the provided message
    if operation == "e":
        encrypt(message, Key_name)
    # if the user would like to decrypt, use the decrypt function to decrypt the provided message
    elif operation == "d":
        decrypt(message, Key_name)


if __name__ == "__main__":
    main()
