"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    new_dict = dict()
    for item in items_to_add:
        new_dict[item] = new_dict.get(item,0) + 1
        
    for item in new_dict:
        current_cart[item] = current_cart.get(item,0) + new_dict[item]
    return current_cart    


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    new_dict = dict()
    for item in notes:
        new_dict[item] = new_dict.get(item,0) + 1
    return new_dict

def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    recipe_dict = dict(recipe_updates)
    return ideas | recipe_dict

def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    #cart = {'Banana': 3, 'Apple': 2, 'Orange': 1, 'Milk': 2}
    #aisle_mapping =  {'Banana': ['Aisle 5', False], 'Apple': ['Aisle 4', False], 'Orange': ['Aisle 4', False], 'Milk': ['Aisle 2', True]})
    #result = {'Orange': [1, 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True], 'Banana': [3, 'Aisle 5', False], 'Apple': [2, 'Aisle 4', False]}
    new_dict = {}
    common_keys = cart.keys() & aisle_mapping.keys()
    for key in common_keys:
        new_dict[key] = [cart[key], *aisle_mapping[key]]
    return dict(sorted(new_dict.items(), reverse=True))        
def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    # fullfillment_cart = {'Orange': [1, 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True], 'Banana': [3, 'Aisle 5', False], 'Apple': [2, 'Aisle 4', False]}

    #store_inventory = {'Banana': [15, 'Aisle 5', False], 'Apple': [12, 'Aisle 4', False], 'Orange': [1, 'Aisle 4', False], 'Milk': [4, 'Aisle 2', True]}

    #result = {'Banana': [12, 'Aisle 5', False], 'Apple': [10, 'Aisle 4', False], 'Orange': ['Out of Stock', 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True]}
    for key,value in store_inventory.items():
        if  key not in fulfillment_cart:
            continue
        val = fulfillment_cart.get(key)[0]
        stock = store_inventory[key][0]
        if val >= stock or stock < 1:
            store_inventory[key].pop(0)
            store_inventory[key].insert(0,"Out of Stock")
        else:            
            store_inventory[key][0]-=val

    return dict(sorted(store_inventory.items(),reverse=True))        
            
    
    
