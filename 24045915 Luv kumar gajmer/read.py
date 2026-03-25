def read_products():
    products = []
    try:
        with open("products.txt", "r") as file:
            for line in file:
                product_info = line.strip().split(",")
                if len(product_info) == 5:
                    product = {
                        "product_name": product_info[0],
                        "brand_name": product_info[1],
                        "quantity": int(product_info[2]),
                        "cost_price": float(product_info[3]),
                        "origin_country": product_info[4]
                    }
                    products.append(product)
                else:
                    print(f"Invalid data format in line: {line.strip()}")
    except FileNotFoundError:
        print("Product file not found. Please ensure 'products.txt' exists.")
    return products

def show_products(products):
    print("\nAvailable Products:")
    print("┌──────────────────────────────────────────────────────────────────────────────────────────────┐")
    print("│ Product Name       │ Brand Name        │ Quantity │ Selling Price │ Country of Origin │       ")
    print("├──────────────────────────────────────────────────────────────────────────────────────────────┤")
    for product in products:
        selling_price = product['cost_price'] * 2
        print(f"│ {product['product_name']:<18} │ {product['brand_name']:<17} │ {product['quantity']:<8} │ {selling_price:<13} │ {product['origin_country']:<17} │")
    print("└──────────────────────────────────────────────────────────────────────────────────────────────┘\n")