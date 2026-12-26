items = {
    "Cement": {"quantity": 20, "price": 350},
    "Paint": {"quantity": 15, "price": 500},
    "Nails": {"quantity": 30, "price": 100},
    "Bricks": {"quantity": 25, "price": 400},
    "Pipes": {"quantity": 12, "price": 600},
    "Tiles": {"quantity": 18, "price": 750},
    "Wires": {"quantity": 10, "price": 450},
    "Screws": {"quantity": 40, "price": 80}
}


class OutOfStockError(Exception):
    pass


def check_stock(item):
    if item not in items:
        raise OutOfStockError("Unknown item: " + item)

    return items[item]["quantity"]


def reduce_stock(item, qty):
    if item not in items:
        raise OutOfStockError("Unknown item: " + item)

    if qty > items[item]["quantity"]:
        raise OutOfStockError("Not enough stock available!")

    items[item]["quantity"] -= qty
    return items[item]["quantity"]