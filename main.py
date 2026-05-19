prenom = "Najib"
age = 41
print ("Je m'appelle",prenom, "et j'ai",age,"ans")
prix = 2300
quantite = 23
total = prix*quantite
print("Le total est:",total)
liste = [23,35,67,47,78]
for i in liste:
    print(i)
note = 67
if note >=10:
    print("Validé")
else:
    print("Non validé")
notes = [2,16,1,18,9,19]
for i in notes:
        if i>=10:
            print("Admis")
        else:
            print("Ajourné")
for i in range(3):
    print("Audit qualité")
fruits = ["Orange","Pastèque","Bannane"]
for i in fruits:
    print(i)
nombres = [1,2,3,4,5]
total = sum(nombres)
print(total)
scores = [75,89,45,36,96,10]
for i in scores:
    if i>=50:
        print("Conforme")
    else:
        print("Non conforme")
score = [72,48,55,90,33,60]
Conforme = 0
Non_conforme = 0
for i in score:
    print("score",i)
    if i>=50:
          print("Conforme")
          Conforme +=1
    else:
        print("Non conforme")
        Non_conforme +=1

print("Nombre de scores conformes:",Conforme)
print("Nombre de scores non conformes:",Non_conforme)
scores = [72, 48, 55, 90, 33, 60]
prix_total = [1200, 800, 1500, 2000, 500, 1700]
conforme = 0
non_conforme = 0
total_conforme = 0
for i in range(len(scores)):
    print("Equipe",i+1)
    print("Score",scores[i])
    if scores[i]>=50:
        print("Conforme")
    else:
        print("Non conforme")
    print("Prix total:",prix_total[i])
fruits = ["fraise","pomme","Orange"]
for i in fruits:
    if i =="pomme":
        print(i,"- j'aime beaucoup")
    else:
        print(i,"- j'aime moins")

scores = [55,42,78]
conformes =0
non_conformes = 0
for i in range(len(scores)):
    print("Equipe",i+1)
    print("Score",scores[i])
    if scores[i]>=50:
        print("Conforme")
        conformes += 1
    else:
        print("Non conforme")
        non_conformes += 1
print("Nombre de scores conformes:",conformes)
print("Nombre de scores non conformes:",non_conformes)
age = [18,7,23,56]
for i in age:
    if i==18:
        print("Admis")
    else:
        print("Non admis")






