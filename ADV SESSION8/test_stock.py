import hardware_shop.stock as stock

print("Cement stock:", stock.check_stock("Cement"))

try:
    stock.reduce_stock("Cement", 5)
    print("Stock reduced successfully")

    stock.reduce_stock("Paint", 50)

except stock.OutOfStockError as e:
    print("Error:", e)

print("Remaining cement:", stock.check_stock("Cement"))