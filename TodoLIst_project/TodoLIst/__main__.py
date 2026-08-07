# TODO: Update the main function to your needs or remove it.


import admin,customer1


def main() -> None:
    while True:
        print("Welcome to TODO LIST application\n") 
        choice = int(input("Choose the Role......\n 1.ADMIN\n 2.Customer\n 3.Exit: \n"))
        role="" 
        match choice:
            case 1:
                role = "admin" 
            case 2:
                role = "customer" 
            case 3:
                print("You GOT Exited FROM THE APPLICATION !!!! THANK YOU !!!!")
                break
        
        if role=="admin":
            print("WELCOME YOU ARE IN THE ROLE OF ADMIN!!!\n")
            print("If you want to exit from the current role and want to get back to the role selection menu, please enter continue choice as NO otherwise enter YES to continue in the current role\n")
            choose = input("Do you want to continue in the current role? (YES/NO): ")
            if choose.upper() == "NO":
                continue
            else:
                username = input("Enter your username: ")  
                password = input("Enter your password: ")
                ad = admin.Admin(username, password) 
                if ad.authenticate_admin(username, password):
                    print("Admin authenticated successfully.")
                    while True:
                        choice = int(input("Choose an action: \n1.Add Customer\n 2.Edit Customer\n 3.Delete Customer\n 4.View Customers\n 5.Exit\n"))
                        match choice:
                            case 1:
                                cid = int(input("Enter customer ID: "))
                                cname = input("Enter customer name: ")
                                username = input("Enter customer username: ")
                                password = input("Enter customer password: ")
                                cus = customer1.Customer(cid, cname, username, password)
                                if ad.add_customer(cus):
                                    print("Customer added successfully.")
                                else:
                                    print("Customer with the same ID already exists.")
                            case 2:
                                cid = int(input("Enter customer ID to edit: "))
                                cname = input("Enter new customer name (leave blank to keep unchanged): ")
                                username = input("Enter new customer username (leave blank to keep unchanged): ")
                                password = input("Enter new customer password (leave blank to keep unchanged): ")
                                if ad.edit_customer(cid, cname or None, username or None, password or None):
                                    print("Customer updated successfully.")
                                else:
                                    print("Customer not found.")
                            case 3:
                                cid = int(input("Enter customer ID to delete: "))
                                if ad.delete_customer(cid):
                                    print("Customer deleted successfully.")
                                else:
                                    print("Customer not found.")
                            case 4:
                                customers = ad.view_customers()
                                if customers:
                                    print("List of Customers:")
                                    for customer in customers:
                                        print(f"ID: {customer.get_cid()}, Name: {customer.get_cname()}, Username: {customer.get_username()}")
                                else:
                                    print("No customers found.")
                            case 5:
                                print("Exiting Admin Menu.")
                                break

        elif role=="customer":
            print("WELCOME YOU ARE IN THE ROLE OF CUSTOMER!!!\n")
            print("If you want to exit from the current role and want to get back to the role selection menu, please enter continue choice as NO otherwise enter YES to continue in the current role\n")
            continue_choice = input("Do you want to continue in the current role? (YES/NO): ")
            if continue_choice.upper() == "NO":
                continue
            else:
                cid = int(input("Enter your customer ID: "))
                cname = input("Enter your customer name: ")
                username = input("Enter your username: ")
                password = input("Enter your password: ") 
                cus = customer1.Customer(cid, cname, username, password)
                if cus.authenticate_customer(username, password):
                    print("Customer authenticated successfully.")
                    while True:
                        if not cus.customer_choice():
                            break
                else:
                    print("Invalid username or password.")

     





if __name__ == "__main__":
    main()
