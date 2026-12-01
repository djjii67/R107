# dico = {'cle1': 10, 'cle2': 20}
# val = dico['cle2']
# dico['cle1'] = 99
# val = dico['cle3'] # Erreur
# dico['cle3'] = 30
#
# del dico['cle2']
# val_sup = dico.pop('cle1')

dico = {'cle1': 10, 'cle2': 20, 'cle3': 30, 'cle4': 40, 'cle5': 50}
#Clé
for cle in dico.keys():
    print(cle)

#Valeurs
for val in dico.values():
    print(val)

#Clés & Valeurs
for cle in dico.keys():
    print(f'la clé : {cle} a pour valeur : {val}')

#Enumeration..
for i, (cle, val) in enumerate(dico.items()):
        print(f'la cle numero {i} : {cle} a pour valeur : {val}')