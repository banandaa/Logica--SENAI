distancia_total=800
distancia_percorrida=90
quilometros_litro=7
custo_combustivel=6.90
tanque_atual=10

quilometro_falta=distancia_total-distancia_percorrida

litros_necessarios=quilometro_falta/7

litro_final= litros_necessarios-tanque_atual

custo_total=litro_final * custo_combustivel

print(f'O combustível necessário será de {litro_final} e o custo gasto na viagem será {custo_total}')