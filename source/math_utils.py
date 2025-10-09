#Skapa en sekvens med 100 och ignorera angivet nr. 
def ign_nbr(a):
    lista = list(range(1, 101))
    for i in lista[:]:
        if i % a == 0:
            lista.remove(i)
    return lista
# print("Namnet på filen är:", __name__)

if __name__ == "__main__":
    print(ign_nbr(5))

def sum_str_of_nbrs(text):
    lista = text.split(",")
    lista = [int(s.strip()) for s in lista]
    #sum(lista)
    sum_lista = 0
    for i in lista:
        sum_lista += i
    return sum_lista

if __name__ == "__main__":
    exempel = "5, 6, 7"
    print(f"summan exempel {exempel} är {sum_str_of_nbrs(exempel)}")

def str_max(text):
    lista = text.split(",")
    lista = [int(s.strip()) for s in lista]
    return max(lista)

if __name__ == "__main__":
    exempel = "5, 6, 7"
    print(f"max exempel {exempel} är {str_max(exempel)}")

def str_min(text):
    lista = text.split(",")
    lista = [int(s.strip()) for s in lista]
    return min(lista)

def str_ave(text):
    lista = text.split(",")
    lista = [int(s.strip()) for s in lista]
    summa = 0
    counter = 0 #len(lista) fungerar också
    for i, value in enumerate(lista):
        summa += value
        counter += 1
    medel = summa/counter
    return medel
if __name__ == "__main__":
    exempel = "5, 6, 7"
    print(f"medel exempel {exempel} är {str_ave(exempel)}") 

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1): #efter roten ur talet, blir det upprepning. 
        if n % i == 0: #Om det är delbart med något annat tal så är det inget primtal
            return False
    return True 

if __name__ == "__main__":
    exempel = 7
    print(f"primtal {exempel} är {is_prime(exempel)}") 

def count_vowels(text):
    vowels = "aeiouyåäöAEIOUYÅÄÖ"
    counter = 0
    for letter in text:
        if letter in vowels:
            counter += 1
    return counter

if __name__ == "__main__":
    exempel = "Hej jag äter Ääpple"
    print(f"antal vokaler i '{exempel}' är {count_vowels(exempel)}") 

