from nlp_module import *
from crypto_module import *
from file_module import *

while True:
    print("\n====== MENU ======")
    print("1. NLP Analysis")
    print("2. Encrypt")
    print("3. Decrypt")
    print("4. Exit")
    
    choice = input("Enter choice: ")

    # ---------------- NLP ---------------- #
    if choice == "1":
        text = read_file("input.txt")
        
        tokens, filtered = preprocess_text(text)
        freq = word_frequency(tokens)
        
        print("\n--- NLP ANALYSIS ---")
        print("Tokens:", tokens)
        print("Filtered:", filtered)
        print("Word Frequency:", freq)
        print("Bigrams:", generate_ngrams(tokens))
        print("Keywords:", extract_keywords(freq))
        print("Character Frequency:", char_frequency(text))
        print("Sentence Length:", sentence_length(text))
        print("Is Hindi:", is_hindi(text))
        print("Sentiment:", sentiment(text))

    # ---------------- ENCRYPT ---------------- #
    elif choice == "2":
        text = read_file("input.txt")

        print("\nChoose Encryption Method:")
        print("1. Caesar Cipher")
        print("2. Substitution Cipher")
        print("3. Vigenere Cipher")
        print("4. Reverse Cipher")
        print("5. Transposition Cipher")

        method = input("Enter choice: ")

        if method == "1":
            shift = int(input("Enter shift value: "))
            encrypted = caesar_encrypt(text, shift)

        elif method == "2":
            encrypted = substitution_encrypt(text)

        elif method == "3":
            key = input("Enter key: ")
            encrypted = vigenere_encrypt(text, key)

        elif method == "4":
            encrypted = reverse_encrypt(text)

        elif method == "5":
            encrypted = transposition_encrypt(text)

        else:
            print("Invalid choice")
            continue

        write_file("output.txt", encrypted)
        print("\nEncrypted text saved to output.txt")

    # ---------------- DECRYPT ---------------- #
    elif choice == "3":
        text = read_file("output.txt")

        print("\nChoose Decryption Method:")
        print("1. Caesar Cipher")
        print("2. Substitution Cipher")
        print("3. Vigenere Cipher")
        print("4. Reverse Cipher")
        print("5. Transposition Cipher")

        method = input("Enter choice: ")

        if method == "1":
            shift = int(input("Enter shift value: "))
            decrypted = caesar_decrypt(text, shift)

        elif method == "2":
            decrypted = substitution_decrypt(text)

        elif method == "3":
            key = input("Enter key: ")
            decrypted = vigenere_decrypt(text, key)

        elif method == "4":
            decrypted = reverse_decrypt(text)

        elif method == "5":
            decrypted = transposition_decrypt(text)

        else:
            print("Invalid choice")
            continue

        print("\nDecrypted Text:")
        print(decrypted)

    # ---------------- EXIT ---------------- #
    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice, try again.")