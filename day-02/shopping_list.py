def append_card(cart, item):
    cart.append(item)
    return cart

def insert_cart(cart, item, index):
    cart.insert(index, item)
    return cart

def remove_cart(cart, item):
    cart.remove(item)
    return cart

if __name__ == '__main__':
    cart = ["apple", "bread", "milk"]

    cart = append_card(cart, "egg")
    print(f"Cart Items: {cart}")
    print(f"\n--------------------------\n")

    cart = insert_cart(cart, "rice", 1)
    print(f"Cart Items: {cart}")
    print(f"\n--------------------------\n")

    cart = remove_cart(cart, "bread")
    print(f"Cart Items: {cart}")
    print(f"\n--------------------------\n")

    print(f"Last Item of Cart is: {cart[-1]}")
    print(f"\n--------------------------\n")

    print(f"First 2 Items of Cart is: {cart[0:2]}")
    print(f"\n--------------------------\n")

    print(f"No. of items in the Cart is: {len(cart)}")
    print(f"\n--------------------------\n")

    




