"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    new_cart = current_cart.copy()

    for product in items_to_add:
        for items in new_cart:
            if items == product:
                new_cart[items] += 1

        new_cart.setdefault(product, 1)

    return new_cart

def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    shopping_list = {}

    for item in notes:
        if len(shopping_list) == 0:
            shopping_list.setdefault(item, 1)
        if item == shopping_list.get(item, ""):
            shopping_list[item] += 1
        else:
            shopping_list.setdefault(item, 1)

    return shopping_list

def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    new_dict = ideas.copy()

    for item in recipe_updates:
        new_dict[item[0]] = item[1]

    return new_dict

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

    new_dict = cart.copy()

    for item in cart:
        #print(item)
        #print(aisle_mapping[item][0])
        #print(cart[item])

        new_dict[item] = [cart[item], aisle_mapping[item][0], aisle_mapping[item][1]]
        #print(new_dict)

    
    return (dict(sorted(new_dict.items(), reverse = True)))

def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for item in store_inventory:
        #print(item) #Das ist das jeweilige element
        #print(store_inventory[item][0]) #Das ist der aktuelle bestand im Laden
        #print(fulfillment_cart[item][0])
        if fulfillment_cart.get(item, "") == "":
            continue
        else:
            store_inventory[item][0] = store_inventory[item][0] - fulfillment_cart[item][0]

            if store_inventory[item][0] == 0:
                store_inventory[item][0] = "Out of Stock"

    return store_inventory