#import json

from methods import *


data = load_file("data/user.json")
print(data)

data.append({
    "name":"pera peric",
    "age":18,
    "height":180,
})

save_file('data/user.json',data)

empty_file('data/user.json')
delete_file('data/user.json')


'''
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
'''