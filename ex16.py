pu=int(input("Entrez le prix unitaire : "))
quantite =int(input("Entrer la quantite : ")) 
taux_de_remise =int(input("Entrer le taux de remise : ")) 
montant = pu*quantite
montant_de_remise = montant*taux_de_remise/100
montant_total = montant-montant_de_remise

print(f"Montant brut est : {montant}\n Remise : {montant_de_remise} \n Montant total : {montant_total}")