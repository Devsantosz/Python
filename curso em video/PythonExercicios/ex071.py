print("=-="*10)
print('{:^30}'.format('BANCO DEV'))
print("=-="*10)

valor = int(input("Qual o valor vc quer sacar? R$"))
total = valor
ced = 50
totalced = 0
while True:
    if total >= ced:
        total -= ced
        totalced += 1
    else:
        if totalced > 0:
            print(f"O total de {totalced} cedulas de R$ {ced}")
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        totalced = 0
        if total == 0:
            break
print("=-="*10)
print(f"Volte sempre!")