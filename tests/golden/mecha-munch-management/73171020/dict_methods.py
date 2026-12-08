"""Functions to manage a users shopping cart items."""


def add_item(current_cart:dict, items_to_ad:list) -> dict:
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    for card_item in items_to_ad:
        if card_item in current_cart:
            current_cart[card_item]=current_cart[card_item] + 1
        else:
            current_cart[card_item]=current_cart.setdefault(card_item, 1)
    return current_cart 

def read_notes(notes:list) -> dict:
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    cart = {}
    [ cart.setdefault(item,1) for item in notes ]
    return cart

def update_recipes(ideas:dict, recipe_updates:dict) -> dict:
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    ideas.update(recipe_updates)
    return ideas


def sort_entries(cart:dict)->dict:
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """
    return dict(sorted(cart.items()))


def send_to_store(cart:dict, aisle_mapping:dict) -> dict:
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    ret_dict = {}
    for cart_item in cart.items():
        cart_item_name=cart_item[0]
        cart_item_amount=cart_item[1]
        
        print(f'{cart_item_name=}, {cart_item_amount=}')

        ret_dict[cart_item_name]=aisle_mapping.setdefault(cart_item_name,["default",False])
        ret_dict[cart_item_name].insert(0,cart_item_amount)

    return dict(reversed(sorted(ret_dict.items())))





def update_store_inventory(fulfillment_cart:dict, store_inventory:dict) -> dict:
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """
    for customer_cart in fulfillment_cart.items():
        print(store_inventory.get(customer_cart[0])[0])
        diff = store_inventory.get(customer_cart[0])[0] - customer_cart[1][0]
        print(f"{diff=}")
        if diff > 0 :
            store_inventory.get(customer_cart[0])[0] -= customer_cart[1][0]
        else:
            store_inventory.get(customer_cart[0])[0] = "Out of Stock"
    return store_inventory
    

"""
update_store_inventory({'Orange': [1, 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True], 'Banana': [3, 'Aisle 5', False], 'Apple': [2, 'Aisle 4', False]},
{'Banana': [15, 'Aisle 5', False], 'Apple': [12, 'Aisle 4', False], 'Orange': [1, 'Aisle 4', False], 'Milk': [4, 'Aisle 2', True]})


{'Banana': [12, 'Aisle 5', False], 'Apple': [10, 'Aisle 4', False], 'Orange': ['Out of Stock', 'Aisle 4', False], 'Milk': [2, 'Aisle 2', True]}
"""