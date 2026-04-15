def caesar_encrypt(text, shift):
    return ''.join(chr((ord(c) + shift) % 65536) if c.strip() else c for c in text)

def caesar_decrypt(text, shift):
    return ''.join(chr((ord(c) - shift) % 65536) if c.strip() else c for c in text)

mapping = {'अ':'क','आ':'ख','इ':'ग','ई':'घ','उ':'च','ए':'ज','ओ':'ट','क':'त','ख':'द','ग':'न'}
reverse_mapping = {v:k for k,v in mapping.items()}

def substitution_encrypt(text, shift=5):
    result = ""
    for char in text:
        if '\u0900' <= char <= '\u097F':  # Hindi range
            result += chr(0x0900 + (ord(char) - 0x0900 + shift) % 128)
        else:
            result += char
    return result


def substitution_decrypt(text, shift=5):
    result = ""
    for char in text:
        if '\u0900' <= char <= '\u097F':
            result += chr(0x0900 + (ord(char) - 0x0900 - shift) % 128)
        else:
            result += char
    return result

def vigenere_encrypt(text, key):
    return ''.join(chr((ord(c) + ord(key[i % len(key)])) % 65536) for i, c in enumerate(text))

def vigenere_decrypt(text, key):
    return ''.join(chr((ord(c) - ord(key[i % len(key)])) % 65536) for i, c in enumerate(text))

def reverse_encrypt(text):
    return text[::-1]

def reverse_decrypt(text):
    return text[::-1]

def transposition_encrypt(text):
    return text[::2] + text[1::2]

def transposition_decrypt(text):
    half = (len(text)+1)//2
    first = text[:half]
    second = text[half:]
    
    result = ""
    for i in range(len(second)):
        result += first[i] + second[i]
    
    if len(first) > len(second):
        result += first[-1]
    
    return result