import random

caracteres="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
longitud=int(input("Escribe la longitud deseada para la contraseña"))
contraseña=""

for i in range(longitud):
    contraseña += random.choice(caracteres)

print("tu contraseña es: "+contraseña)
