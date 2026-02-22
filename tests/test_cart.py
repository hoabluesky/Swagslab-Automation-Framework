def test_add_item_to_cart(inventory_page, cart_page):
    item_name = "Sauce Labs Backpack"
    inventory_page.add_item_to_cart(item_name)
    inventory_page.go_to_cart()
    cart_page.assert_item_in_cart(item_name)