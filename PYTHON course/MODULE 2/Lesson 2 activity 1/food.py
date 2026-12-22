pasta = ("Pasta Arrabiata", "Italian", 20, "Medium")
burrito = ("Veg Burrito", "Mexican", 45, "Hard")

all_recipes = (pasta, burrito)       
print(pasta[0], "|", pasta[-1]) 

print(all_recipes[1][2])             
print(pasta[1:3])  

for item in pasta:                 
    print(" -> ", item)

print("Mexican" in burrito)


pasta_list =["tomato","garlic","oliveoil","chilli","pasta","garlic"]
burritos_list =["Rice","Origano","Onion","Garlic","tomato","spices"]

pasta_items = set(pasta_list)

items = {"tomato", "garlic", "chilli"}
items.add("basil")                   
items.add("garlic")                  
items.discard("chilli")              
items.discard("basil")             
print(sorted(items))

pasta_items.discard("chilli")
pasta_items.discard("basil")


pasta = {"tomato", "garlic", "olive oil", "pasta"}
burrito = {"rice", "garlic", "onion", "tomato"}

every_item = pasta_items.union(burritos_list)
shared = pasta_items.intersection(burritos_list)
only_pasta = pasta_items.difference(burritos_list)
not_shared =pasta_items.symmetric_difference(burritos_list)
