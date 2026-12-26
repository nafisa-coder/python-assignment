import hardware_shop.pricing as pricing
from hardware_shop.stock import reduce_stock, OutOfStockError
from hardware_shop import new_bill_number
import hardware_shop.stock as stock


def make_bill(customer, item, boxes):

    print("\nCustomer:", customer)
    print("Bill Number:", new_bill_number())
    print("Item:", item)
    print("Boxes:", boxes)

    try:
        reduce_stock(item, boxes)

        price = stock.items[item]["price"]
        amount = price * boxes

        gst = pricing.gst_amount(amount)
        total = amount + gst

        final_total = pricing.round_down_to_five(total)

        print("GST: ₹", gst)
        print("Total: ₹", final_total)

    except OutOfStockError as e:
        print("Order failed:", e)


make_bill("Asha", "Cement", 2)
make_bill("Ravi", "Paint", 3)
make_bill("Mehul", "Tiles", 25)