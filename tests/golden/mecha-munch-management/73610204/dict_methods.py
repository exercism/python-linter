"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add: list):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    items_names = set(list(current_cart.keys()) + list(items_to_add))
    for item in items_names:
        current_cart[item] = current_cart.get(item,0) + items_to_add.count(item)
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    return dict.fromkeys(notes, 1)


def update_recipes(ideas, recipe_updates: list[tuple[str,str]]):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    new_ideas = {name: contents for name, contents in recipe_updates}
    # for name, contents in recipe_updates:
    #     ideas.setdefault(name,contents)
    return ideas | new_ideas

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
    # reversed_cart = {}
    # for item, count in reversed(cart.items()):
    #     reversed_cart[item] = [count, *aisle_mapping[item]]
    # # x = {item: [count, *aisle_mapping[item]] for item, count in reversed(cart.items())}
    # return reversed_cart

    return dict(reversed(sorted({item: [cart[item], *aisle_mapping[item]] for item in cart}.items())))



def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    for cart_item, item_info in fulfillment_cart.items():
        new_item_count = store_inventory[cart_item][0] - item_info[0]
        store_inventory[cart_item] = [new_item_count if new_item_count > 0 else 'Out of Stock', *store_inventory[cart_item][1:]]

    return store_inventory
