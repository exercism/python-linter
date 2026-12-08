"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
   for item in items_to_add:
       if item in current_cart:
           current_cart[item] += 1
       else:
           current_cart[item] = 1
   return current_cart
print(add_item({'Banana': 3, 'Apple': 2, 'Orange': 1},
              ('Apple', 'Apple', 'Orange', 'Apple', 'Banana')))
    

def read_notes(notes):
    sepet = {}
    for item in notes:
       sepet[item] = 1
    return sepet
print(read_notes(('Banana','Apple', 'Orange')))
        
    

def update_recipes(ideas, recipe_updates):
    for tarif_adı, malzemeler in recipe_updates:
       ideas.update({tarif_adı:malzemeler})
    return ideas
print(update_recipes(
    {'Banana Bread' : {'Banana': 1, 'Apple': 1, 'Walnuts': 1, 'Flour': 1, 'Eggs': 2, 'Butter': 1},
     'Raspberry Pie' : {'Raspberry': 1, 'Orange': 1, 'Pie Crust': 1, 'Cream Custard': 1}},
    (('Banana Bread', {'Banana': 4,  'Walnuts': 2, 'Flour': 1, 'Butter': 1, 'Milk': 2, 'Eggs': 3}),)
    ))

def sort_entries(cart):
   new_cart = {}
   sıralı_ürünler =sorted(cart)
   for ürün in sıralı_ürünler:
       new_cart[ürün] = cart[ürün]
   return new_cart
print(sort_entries({'Banana': 3, 'Apple': 2, 'Orange': 1}))
    

def send_to_store(cart, aisle_mapping):
    new_cart = {}
    sıralı_ürünler = sorted(cart,reverse=True)
    for ürün in sıralı_ürünler:
        new_cart[ürün] = [cart[ürün]] + aisle_mapping[ürün]
    return new_cart
print(send_to_store({'Banana': 3, 'Apple': 2, 'Orange': 1, 'Milk': 2},
                  {'Banana': ['Aisle 5', False], 'Apple': ['Aisle 4', False], 'Orange': ['Aisle 4', False], 'Milk': ['Aisle 2', True]}))
      
def update_store_inventory(fulfillment_cart, store_inventory):
    for ürün in fulfillment_cart:
        stok_miktar = store_inventory[ürün][0] - fulfillment_cart[ürün][0]
        store_inventory[ürün][0] = stok_miktar
        if stok_miktar == 0:
            store_inventory[ürün][0] = "Out of Stock"
    return store_inventory
print(update_store_inventory({'Orange': [1, 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True], 'Banana': [3, 'Aisle 5', False], 'Apple': [2, 'Aisle 4', False]},
{'Banana': [15, 'Aisle 5', False], 'Apple': [12, 'Aisle 4', False], 'Orange': [1, 'Aisle 4', False], 'Milk': [4, 'Aisle 2', True]}))