secondes = float(input("Entrer les secondes : "))

heures = secondes // 3600
reste = secondes % 3600

minutes = reste // 60
secondes_restantes = reste % 60

print(f"Heures : {int(heures)}")
print(f"Minutes : {int(minutes)}")
print(f"Secondes restantes : {int(secondes_restantes)}")