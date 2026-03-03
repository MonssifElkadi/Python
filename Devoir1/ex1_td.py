while True:
    txt = input("entrer vos age : ")
    if txt =='':
        print("peu pas avoir une reponse vide")
        continue
    try :
        age=int(txt)
        break
    except ValueError:
        print('error')
        continue


if age <=12 : print("ENFANT")
elif age>12 and age<=17: print("adolescent")
elif age>18 and age <=64 : print("adulte")
else : print("senior")