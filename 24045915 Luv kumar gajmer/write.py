import os
import datetime

def generate_sales_invoice(customer_name, sold_items, total_amount):
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    file_name = f"sales_invoice_{timestamp}.txt"
    
    with open(file_name, 'w') as file:
        file.write("==== Sales Invoice ====\n")
        file.write(f"Customer: {customer_name}\n")
        file.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        file.write("Sold Items:\n")
        for item in sold_items:
            file.write(f"Product: {item['product_name']}, Brand: {item['brand_name']}, Quantity: {item['quantity']} (Free: {item['free']} items)\n")
        
        file.write(f"\nTotal Amount: {total_amount} NPR\n")
    
    print(f"Sales Invoice generated: {file_name}\n")


def generate_restock_invoice(vendor_name, restocked_items, total_cost):
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    file_name = f"restock_invoice_{timestamp}.txt"
    
    with open(file_name, 'w') as file:
        file.write("==== Restock Invoice ====\n")
        file.write(f"Vendor: {vendor_name}\n")
        file.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        file.write("Restocked Items:\n")
        for item in restocked_items:
            file.write(f"Product: {item['product_name']}, Brand: {item['brand_name']}, Quantity: {item['quantity']}, Cost Price: {item['cost_price']} INR\n")
        
        file.write(f"\nTotal Cost: {total_cost} INR\n")
    
    print(f"Restock Invoice generated: {file_name}\n")


def write_products(products):
    with open("products.txt", "w") as file:
        for product in products:
            
          file.write(f"{product['product_name']}, {product['brand_name']}, {product['quantity']}, {product['cost_price']}, {product['origin_country']}\n")
    
       print(f"Products updated and saved to {product_file}\n")
           