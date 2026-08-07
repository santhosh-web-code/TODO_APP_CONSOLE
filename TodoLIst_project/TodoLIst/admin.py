class Admin:
    def __init__(self,username, password):
        self.username = username
        self.password = password 
        self.customersLIst = [] 

    def authenticate_admin(self, username, password):
        if username =="admin" and password == "Admin@123":
            return True
        else:
            return False 

    def get_customer_by_id(self, customer_id):
        for customer in self.customersLIst:
            if customer.get_cid() == customer_id:
                return customer
        return None
    
    def add_customer(self, customer):
        customer_id = customer.get_cid()
        if self.get_customer_by_id(customer_id) is None:
            self.customersLIst.append(customer)
            return True
        else:
            return False  

    def edit_customer(self, customer_id, cname=None, username=None, password=None):
        customer = self.get_customer_by_id(customer_id)
        if customer is not None:
            if cname is not None:
                customer.set_cname(cname)
            if username is not None:
                customer.set_username(username)
            if password is not None:
                customer.set_password(password)
            return True
        else:
            return False 

    def delete_customer(self, customer_id):
        customer = self.get_customer_by_id(customer_id)
        if customer is not None:
            self.customersLIst.remove(customer)
            return True
        else:
            return False 

    def view_customers(self):
        return self.customersLIst

    
        