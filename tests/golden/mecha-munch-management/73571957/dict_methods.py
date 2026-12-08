"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """

    for item in set(items_to_add):
        current_cart[item] = current_cart.setdefault(item, 0) + items_to_add.count(item)
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

    new_dict = dict.fromkeys(notes, 1)
    return new_dict
    

def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """

    update_dict = {key: value for key, value in recipe_updates}
    ideas.update(update_dict)
    return ideas


def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """

    sorted_cart = dict(sorted(cart.items()))
    return sorted_cart
    

def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """

    goods = {}
    for key, value in cart.items():
        goods[key] = [value, *aisle_mapping[key]]
    sorted_goods = dict(sorted(goods.items(), reverse=True))
    return sorted_goods
    

def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

    current_inventory = {}
    for key, value in store_inventory.items():
        # 1. 安全获取用户购买的数量，如果没买就是 0
        ordered_qty = fulfillment_cart.get(key, [0])[0]
        # 2. 计算剩余库存
        remaining = value[0] - ordered_qty
        # 3. 判断是否缺货，并保留货架信息
        if remaining <= 0:
            current_inventory[key] = ["Out of Stock"] + value[1:]
        else:
            current_inventory[key] = [remaining] + value[1:]
            
    return current_inventory
