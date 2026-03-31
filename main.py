import json

with open('data/user.json', 'r')as file:#ucitava podatke iz fajla i stavlja u varijablu file
    data = json.load(file)#iscita podatke iz fajla u json
    print(data)

    #dodavanje el
    data.append({
        'name':'mina ostojic',
        'age':18,
        'height':180,
        'gender':'female'
    })

    print(data)



#upisivanje u fajl

with open('data/user.json', 'w')as file:
    json.dump(data,file,indent=4)#sta upisujemo, gde upisujemo,indent za formatiranje