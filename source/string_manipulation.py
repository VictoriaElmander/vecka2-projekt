def ign_vowels(mening):
    vowels = "aeiouyåäöAEIOUYÅÄÖ"
    ny_mening = ""
    for bokstav in mening:
        if bokstav not in vowels:
            ny_mening += bokstav
    return ny_mening
def ign_consonants(mening):
    vowels = "aeiouyåäöAEIOUYÅÄÖ"
    ny_mening = ""
    for bokstav in mening:
        if bokstav in vowels:
            ny_mening += bokstav
    return ny_mening
def print_backwards(mening):
    return mening[::-1]

#print("Hej ALLA TEST")