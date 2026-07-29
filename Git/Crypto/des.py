import copy
from des_constants import *
from des_keygen import get_round_keys
from des_shared import permutate


def encrypt(plaintext: str, key: int) -> str:
    """
    This function will encrypt a plaintext message using the DES algorithm.
    :param plaintext: str, message to be encrypted. ASCII.
    :param key: int, 64-bit. DES key
    :return: str, encrypted message. ASCII.
    """

    # get blocks from plaintext
    blocks = get_blocks(plaintext)

    # get round-keys from key
    round_keys = get_round_keys(key)

    cipher_text_blocks = []
    for block in blocks:
        # we copy the blocks to avoid changing the original blocks / round keys
        tmp_block = copy.copy(block)
        tmp_round_keys = copy.deepcopy(round_keys)

        encrypted_block = encrypt_block(tmp_block, tmp_round_keys)
        cipher_text_blocks.append(encrypted_block)

    ciphertext = get_text_from_blocks(cipher_text_blocks)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    """
    This function will decrypt a ciphertext message using the DES algorithm
    :param ciphertext: str, message to be decrypted. ASCII
    :param key: int, 64 bit. DES key
    :return: str, resulting plaintext. ASCII.
    """
    blocks = get_blocks(ciphertext)
    
    round_keys = get_round_keys(key)
    
    plaintext_blocks = []
    for block in blocks:
        decrypted_block = decrypt_block(block, round_keys)
        plaintext_blocks.append(decrypted_block)
    
    plaintext = get_text_from_blocks(plaintext_blocks)
    
    return plaintext


def encrypt_block(block: list[int], round_keys: list[list[int]]) -> list[int]:
    """
    Performs the DES encrypt operation on the specified block using the passed round keys
    :param block: list[int], 64 bits
    :param round_keys: list[list[int]]. 16 round keys, each 48 bits
    :return: list[int], 64 bits
    """

    # perform the initial permutation
    block = INITIAL_PERMUTATION(block)
    # split block into left and right half
    left_half , right_half = block[:32], block[32:]
    # complete 16 rounds
    for round_num in range(16):
        tmp = right_half

        # expand right half
        expanded_right_half = expand_right_half(right_half)
        # xor right half with round key
        xor_result = expanded_right_half ^ round_key
        # perform substitution on right half
        substituted_result = substitution(xor_result)
        # perform permutation on right half
        permuted_result = PERMUTATION(substituted_result)
        # xor with left half
        right_half = left_half ^ permuted_result

        # the original right half becomes the new left half
        left_half = tmp

    # after all 16 rounds, concatenate the right and left half
    block = FINAL_PERMUTATION(right_half + left_half)
    # perform final permutation


    return block


def get_blocks(text: str) -> list[list[int]]:
    """
    separates text into blocks of 64-bits. Assumes one byte for each character with ASCII encoding
    :param text: str, message
    :return: list[bytearray], list of blocks
    """

    blocks = []
    current_block = []
    for char in text:
        # convert each character into an array of bits
        char_bits = [int(x) for x in bin(ord(char))[2:]]

        # add the bits to the current block with 0-padding to ensure a full byte (8 bits) is added
        current_block += [0] * (8 - len(char_bits))
        current_block += char_bits

        # for Brennon
        if len(current_block) % 8:
            print("Problem in get_blocks function. Size not divisible by 8.")
        elif len(current_block) > 64:
            print("Problem in get_blocks function. Block size too large.")

        # append and start next block once the block size is 64
        if len(current_block) == 64:
            blocks.append(current_block)
            current_block = []

    # perform padding on the last block if necessary
    if 64 > len(current_block) > 0:
        current_block += [0, 1, 1, 1, 1, 1, 1, 1] * ((64 - len(current_block)) // 8)

    # add final block to blocks
    if len(current_block) > 0:
        blocks.append(current_block)

    return blocks


def get_text_from_blocks(blocks: list[list[int]]) -> str:
    """
    converts list of blocks into a string
    :param blocks: list[list[int]], list of 64-bit blocks
    :return: str
    """

    ciphertext = ""
    # for each block
    for block in blocks:
        # 8 bytes in each block
        for byte_num in range(8):
            byte_val = 0
            # 8 bits in each byte
            for bit_num in range(8):
                byte_val += block[byte_num * 8 + bit_num] * (2 ** (7 - bit_num))

            ciphertext += chr(byte_val)

    return ciphertext


def expand(block: list[int]) -> list[int]:
    """
    Expands block using the expansion function for DES
    :param block: list[int], 32 bits
    :return: list[int], 48 bits
    """
    new_list = block + ([0] * 16)
    return permutate(new_list, EXPANSION)


def xor(barray1: list[int], barray2: list[int]) -> list[int]:
    """
    performs bitwise xor between two bit arrays. Must have same size.
    :param barray1: list[int]
    :param barray2: list[int]
    :return: list[int]
    """
    result = [barray1[i] ^ barray2[i] for i in range(len(barray1))]
    return result


def substitute(block: list[int]) -> list[int]:
    """
    performs the DES substitution step
    :param block: list[int], 48 bits
    :return: list[int], 32bits
    """

    result = []

    # get 6-bit chunks of block
    chunks = [block[i * 6: i * 6 + 6] for i in range(8)]

    for idx, chunk in enumerate(chunks):

        # convert to s-box index
        row = chunk[0] * 2 + chunk[5]
        col = chunk[1] * 8 + chunk[2] * 4 + chunk[3] * 2 + chunk[4]
        s_box_idx = row * 16 + col

        val = S_BOXES[idx][s_box_idx]

        val_bin = [int(x) for x in bin(val)[2:]]
        val_bin = [0] * (4 - len(val_bin)) + val_bin

        # for Brennon
        if len(val_bin) != 4:
            print("Error in substitute function. result of s-box lookup is not 4bits.")

        result += val_bin

    return result
