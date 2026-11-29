class Bank(Exception):

    def display(self):
        print("This is your balance -->",self.acc_balance)
    def info(self):
        
        try:
            
            self.pin=int(input("Enter Your Pin:"))
            if self.pin != 1111:
                raise ValueError ("Invalid Pin")
    
            
            try:
                        
                self.acc_balance=int(input("Enter Account Balance:"))
                self.deposit=int(input("Enter Ampount to deposit:"))
                self.withdrawal=int(input("Enter Amount to Withdraw:"))
                        
                self.acc_balance=self.acc_balance+self.deposit
            
                        
            
                if self.withdrawal > self.acc_balance:
                    raise Bank ("Insufficient Balance")
                self.acc_balance=self.acc_balance-self.withdrawal
                b1.display()
       
            except Bank as e:
                        print("Value Error:",e)
        except ValueError as e1:
            print("Wrong Input:",e1)
                                        
           
b1=Bank()
b1.info()

    