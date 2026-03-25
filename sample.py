has_keycard = input ("Do you have a keycard?: ")
knows_password = input ("Do you know the password?: ")

is_admin = input ("Talk true, u be admin?: ")

print(has_keycard)

if has_keycard and knows_password or is_admin:
    print("Access Granted")
    #Problems
elif has_keycard == "":
    print('You must let us know if you have keycard or not')
else:
    print("Access Denied")
    # Online Shopping
    cart_items = int(input("Enter the number of items in your cart: "))
    if cart_items > 0:
        print("product available you have " + cart_items + " items in y")
    else:
        print("add product to your fucking cart")

    # traffic Light

