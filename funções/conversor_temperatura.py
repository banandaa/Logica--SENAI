def conversao_fahrenheit (celsius) :
        conversao_fahrenheit = celsius * 1.8 +32
        return conversao_fahrenheit

def conversao_kelvin (celsius) :
        conversao_kelvin = celsius + 237
        return conversao_kelvin

celsius= float(input('Digite uma temperatura em graus celsius:'))

conversao_fahrenheit (celsius)
conversao_kelvin (celsius)

print(f' A temperatura em Fahrenheit é {conversao_fahrenheit (celsius)}' )
print(f'A temperatura em Kelvin é {conversao_kelvin(celsius)}' )
 