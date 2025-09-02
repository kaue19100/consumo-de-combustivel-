

nome = input('qual o seu nome ?')
km = float(input(f'{nome} qual a distancia que foi percorrida em km ? '))
combustivel = float(input('qual a quantidade de litros de combustivel gastos nessa distancia ?'))
consumo_medio = km / combustivel

if consumo_medio < 8.0: 
    print(f'{nome} seu carro tem um alto consumo de combustivel ({consumo_medio:.2f}) !!! vá até o mecanico mais proximo e faça uma revisão nos pneus e no motor')
elif consumo_medio < 12.0: 
    print(f'{nome}, a média de consumo de combustivel do seu carro é {consumo_medio:.2f}. sendo assim seu carro tem um consumo médio de combustivel  ')
else: 
    print(f'{nome}, a média de consumo de combustivel do seu carro é {consumo_medio:.2f}. seu carro é incrivelmente economico')