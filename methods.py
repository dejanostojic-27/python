import json
import os


def load_file(filename):
    with open(filename, 'r')as file:
     data = json.load(file)
     return data


def save_file(filename, data):
    with open(filename, 'w')as file:
        json.dump(data, file,indent=4)


#brisanje fajla

##losi primeri funkcija jer rade samo jednu stvar 


def delete_file(filename):
    os.remove(filename)


def empty_file(filename):
    open(filename, 'w').close()

def empty_file2(filename):
    save_file(filename, '')