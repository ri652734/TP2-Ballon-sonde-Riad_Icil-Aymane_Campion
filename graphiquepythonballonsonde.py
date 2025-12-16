import csv
import matplotlib.pyplot as plt

x1 = [] ##Pression
y1 = [] ##Temps en secondes
y2 = [] ##Température intérieur 
y3tempext = [] ## Température extérieur
xvitesse = [] ##Vitesse
alt = [] ##Altitude



with open("Donnees.csv", newline= "") as f: ##importation du fichier csv
    reader = csv.reader(f, delimiter=';')
    next(reader)
    for colonne in reader:
        if len(colonne) >= 2:
            h,m,s = colonne[0].split(":") ## afin de convertir de temps en secondes pour faire le graphique
            sec = int(h)*3600 + int (m)*60 + float(s)
            x1.append(sec)
            y1.append(float(colonne[8]))
            y2.append(float(colonne[5]))
            y3tempext.append(float(colonne[6]))
            xvitesse.append(float(colonne[3]))
            alt.append(float(colonne[3]))

## Pression en fonction du temps en sec (PLus le ballon monte moins il y a d'air au dessus de lui donc la pression atmosphérique diminue puis le ballon eclat et redescends donc la pression rechute)
plt.plot(x1,y1)
plt.xlabel("Temps en secondes")
plt.ylabel("Pression")
plt.show()

##Température à l'interieur et à l'exterieur en fonction du temps en sec
plt.plot(x1, y2)
plt.plot(x1, y3tempext)
plt.xlabel("Temps en secondes")
plt.ylabel("Température à l'intérieur du ballon en bleu et la température à l'extérieur en orange")
plt.show()

##Altitude en fonction de la vitesse (+ pression car - de pression = + de vitesse)
plt.plot(xvitesse, alt)
plt.xlabel("Vitesse")
plt.ylabel("Altitude")
plt.show()

##Température en fonction de l'alt (Lorque l'on rentre dans la Troposphère on voit une baisse puis lorsque l'on rentre dans la stratosphère on peut observer une remonté ) 
plt.plot(alt, y3tempext)
plt.xlabel("Altitude")
plt.ylabel("Température à l'extérieur")
plt.show()

## Pression en fonction de l'altitude loi barométrique 
plt.plot(y1, alt)
plt.ylabel("Altitude")
plt.xlabel("Pression")
plt.show()
