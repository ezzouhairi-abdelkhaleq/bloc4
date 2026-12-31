def prix_course(compteur,heure):
    resultat=0
    if heure<=0 or heure>=24 :
        return resultat
    else :
        if  heure>=20 or heure<6:
            resultat=compteur*1.5
            return resultat
        else :
            resultat=compteur
            return resultat

assert prix_course(10,24)==0
assert prix_course(5,19)==5
assert prix_course(10,5)==15

print('bravo')