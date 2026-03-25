import read
import operation

# Create the sample products.txt file
sample_data = """Vitamin C Serum,Garnier,200,1000,France
Skin Cleanser,Cetaphil,100,280,Switzerland
Sunscreen,Aqualogica,200,700,India
"""

with open("products.txt", "w") as f:
    f.write(sample_data)

def main():
    products = read.read_products()

    while True:
        print("==== WeCare Skin Care System ====")
        print("1. Sell Products")
        print("2. Restock Products")
        print("3. Show Products")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            operation.sell_products(products)
        elif choice == '2':
            operation.restock_products(products)
        elif choice == '3':
            read.show_products(products)
        elif choice == '4':
            print("Exiting program. Byebye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
