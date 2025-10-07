# Encode and Decode Strings
# Dessign an algorithm to encode a list of strings to a string. The recorded string is then sent over the network
# and is decoded back to the original string


def encode_string(s: list):
    encoded_string=''
    for item in s:
        encoded_string+=f'{item}$'

    return encoded_string


print(encode_string(['abc','def']))


def decode_string(s:str):
    decoded_list=s.split('$')
    return decoded_list[:-1]

print(decode_string('abc$def$'))