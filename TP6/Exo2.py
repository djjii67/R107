nom_equipement = "SW_01"
debit = 987.654321
nb_paquets = 123456789
taux_perte = 0.0

print("Equipement : %s" %nom_equipement)
print("Debit : %s.2f Mbits" %debit)
print("Nombre de paquets : %d" %nb_paquets)

print("\nEquipement : {}".format(nom_equipement))
print("Debit : {:.2f} Mbits".format(debit))
print("Nombre de paquets : {}".format(nb_paquets))

print(f"\nEquipement : {nom_equipement}")
print(f"Debit : {debit:.2f} Mbits")
print(f"Taux de perte : {taux_perte:.2%}")
print(f"Nombre de paquets : {nb_paquets}")
print(f"Nombre de paquets : {nb_paquets:,}")
print(f"Nombre de paquets : {nb_paquets:_}")
print(f"Nombre de paquets : *{nb_paquets:>12}*")
print(f"Nombre de paquets : *{nb_paquets:^12}*")
print(f"Nombre de paquets : *{nb_paquets:<12}*")


