print("Mini Projet : Système de recommandation de films")
print("C'est un système qui recommande des films à un utilisateur en fonction des notes données par d'autres utilisateurs similaires.")
print("===============================================")
Utilisateurs = {
    'Amy': {'Family Plot':10, 'Rebecca':5, 'Spellbound':9, 'Star Trek':6},
    'Bill': {'Apocalypto':8, 'Braveheart':3, 'Rebecca':10, 'Spellbound':5, 'Star Trek':7},
    'Cathy': {'Spaceballs':7, 'The Ice Storm':4, 'Family Plot':5, 'Rebecca':9, 'Spellbound':1},
    'Dave': {'Braveheart':5, 'Rebecca':7, 'Spellbound':4},
    'Ernie': {'Apocalypto':3, 'Braveheart':8, 'Rebecca':1, 'Star Trek':7},
    'Fiona': {'The Ice Storm':3, 'Family Plot':10, 'Rebecca':6, 'Spellbound':10}
}

def manathan(noteD1, noteD2):
    d=0
    for film in noteD1.keys():
        if film in noteD2.keys():
            d+= abs(noteD1[film]-noteD2[film])      
    return d
print(manathan(Utilisateurs['Amy'], Utilisateurs['Bill']))
# //cherchons la persoone la plus proche de l'Utilisateurs 

def Recherche(cible):
    dmin=72
    Uproche= None
    for U in Utilisateurs.keys():
        if U!= cible:
            d= manathan(Utilisateurs[cible], Utilisateurs[U])
            if(d<dmin):
                dmin=d
                Uproche=U    
    return Uproche
print(Recherche('Amy'))

def recommandation(cible):
    recomandation=[]
    Uproche= Recherche(cible)
    for K in Utilisateurs[Uproche].keys():
        if (K not in Utilisateurs[cible].keys()):
            recomandation.append(K)
    return recomandation


for i in Utilisateurs.keys():
    print(i, recommandation(i))      
