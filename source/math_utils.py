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
