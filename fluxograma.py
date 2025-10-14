# Criar lista vazia
lista = []

# Entrada de dados: 5 números entre 0 e 10
while len(lista) < 5:
    try:
        valor = int(input(f"Digite o {len(lista)+1}º número (0 a 10): "))
        if 0 <= valor <= 10:
            lista.append  (valor)
        else:
            print("Número fora do intervalo. Tente novamente.  ")
    except ValueError:
        print("Entrada inválida. Digite um número inteiro." )

print("\nLista final:", lista)

# Verifica se o número  9 aparece e quantas vezes

if 9 in lista:
    print(f"O número 9 aparece { lista.count(9)} vez(es)." )
else:
    print("O número 9 não aparece na lista.")

# Verifica a posição do primeiro 3 (se existir)


if 3 in lista:
    print(f"O número 3 aparece primeiro na posição {lista.index(3)}.")
else:
    print("O número 3 não aparece na lista.")

# Mostra os números pares
pares = [n for n in lista if n % 2 == 0]
if pares:
    print("Números pares encontrados:", pares)
else:
    print("Não há números pares na lista.")
