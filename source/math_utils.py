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
