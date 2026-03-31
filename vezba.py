import json
from methods import load_file
#with open("data/products.json", 'r')as file:

   # product = json.load(file)
  #  print(product)




products = load_file('data/products.json')
print(products)