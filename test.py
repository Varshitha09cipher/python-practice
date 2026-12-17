balance = 500
amount =float(input("how much would you like to withdraw :"))
if amount > balance :
 print(f" insufficiant funds you only have {balance}")
 
elif amount <= 0 :
 print("invalid funds")

else:
    balance =  balance - amount
    print(f"your new balance is {balance}")
    
