import read
import write

def sell_products(products):
    read.show_products(products)
    customer_name = input("Enter customer name: ").strip()
    sold_items = []
    total_amount = 0

    while True:
        product_name = input("Enter product name to buy (or 'q' to quit buying): ").strip()
        if product_name.lower() == 'q':
            break
        
        product = next((p for p in products if p['product_name'].lower() == product_name.lower()), None)
        if not product:
            print("Product not found!")
            continue

        if product['quantity'] <= 0:
            print("Sorry, product out of stock.")
            continue

        try:
            quantity = int(input("Enter quantity to buy: "))
            if quantity <= 0:
                print("Enter a positive quantity.")
                continue

            free_items = quantity // 3
            total_takeaway = quantity + free_items

            if total_takeaway > product['quantity']:
                print(f"Not enough stock. Available: {product['quantity']}")
                continue

            product['quantity'] -= total_takeaway

            selling_price = product['cost_price'] * 2
            amount = quantity * selling_price
            total_amount += amount

            sold_items.append({
                "product_name": product['product_name'],
                "brand_name": product['brand_name'],
                "quantity": quantity,
                "free": free_items
            })

        except ValueError:
            print("Invalid quantity entered.")
    
    if sold_items:
        write.generate_sales_invoice(customer_name, sold_items, total_amount)
        write.write_products(products)
        print("Sale completed successfully!\n")
    else:
        print("No products were sold.\n")

def restock_products(products):
    vendor_name = input("Enter vendor/supplier name: ").strip()
    restocked_items = []
    total_cost = 0

    while True:
        product_name = input("Enter product name to restock (or 'q' to quit restocking): ").strip()
        if product_name.lower() == 'q':
            break

        try:
            quantity = int(input("Enter quantity to add: "))
            new_cost_price = float(input("Enter new cost price (if same, re-enter old cost): "))
            if quantity <= 0 or new_cost_price <= 0:
                print("Enter positive numbers only.")
                continue

            product = next((p for p in products if p['product_name'].lower() == product_name.lower()), None)
            if product:
                product['quantity'] += quantity
                product['cost_price'] = new_cost_price
            else:
                brand = input("Enter brand name: ")
                country = input("Enter country of origin: ")
                products.append({
                    "product_name": product_name,
                    "brand_name": brand,
                    "quantity": quantity,
                    #"cost_price": new_cost_price, #Removed on purpose
                    "origin_country": country
                })
            restocked_items.append({
                "product_name": product_name,
                "brand_name": product['brand_name'] if product else brand,
                "quantity": quantity,
                "cost_price": new_cost_price
            })
            total_cost += quantity * new_cost_price

        except ValueError:
            print("Invalid input. Try again.")

    if restocked_items:
        write.generate_restock_invoice(vendor_name, restocked_items, total_cost)
        write.write_products(products)
        print("Restock completed successfully!\n")
    else:
       print("No products restocked.\n")