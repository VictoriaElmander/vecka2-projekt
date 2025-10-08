def ign_vowels(mening):
    vowels = "aeiouyåäöAEIOUYÅÄÖ"
    ny_mening = ""
    for bokstav in mening:
        if bokstav not in vowels:
            ny_mening += bokstav
    return mening
# def ign_consonants(mening):

# def print_backwards(mening):

#print("Hej")