import mysql.connector


 
mydb = mysql.connector.connect(host="localhost",user="root",password="ashish282007",
database="bankinfo")

mycursor = mydb.cursor()

sql = "INSERT INTO acccreate(username,accountno,phone,depositammount) VALUES (%s, %s,%s, %s)"

def main_menu():
    print("                         ***///WELCOME TO GLA BANK\\\*** ")
    print(" MAIN MENU")
    print("   1. NEW ACCOUNT")
    print("   2. AMOUNT DEPOSIT")
    print("   3. AMOUNT WITHDRAW")
    print("   4. MODIFY ACCOUNT")
    print("   5. SHOW ACCOUNT DETAILS")
    print("   6. EXIT")
    print("   SELECT YOUR OPTION (1-6) ")


    
def open_account():
    sql = "INSERT INTO acccreate(username,accountno,phone,depositammount) VALUES (%s, %s,%s, %s)"
    Holder_name=input("Enter Name")
    Account_no=int(input("Enter account no.: "))
    acc=str(Account_no)
    '''while Account_no!=0:
        count+=1
        Account_no=Account_no//10'''
    if (len(acc)<14):
        print("Invalid account")
        print("Please try again for security reason")
        ch=int(input("Enter number"))
    else:
        mobile_no=int(input("Enter mobile number(10 digits )"))
        mob=str(mobile_no)
        '''while mobile_no!=0:
            count1+=1
            mobile_no=mobile_no//10'''
        if (len(mob)<10):
            print("Enter valid mobile number")
            print("Start again this process for security purpose")
            ch=int(input("choose number"))
        else:
            print("Congratulations your account has been created successfully")
        deposit=int(input("Enter amount to be deposit"))
    val = (Holder_name, acc, mob, deposit)
    mycursor.execute(sql, val)
    mydb.commit()

    print(mycursor.rowcount, "record inserted.")



def deposit_amount():
    acc=int(input("Enter account number: "))
    sql="select depositammount from acccreate where accountno='"+str(acc)+"'"
    mycursor.execute(sql)
    myresult = mycursor.fetchone()
    mydb.commit()
    a=myresult[0]
    print("Available amount:")
    print(a)
    deposit=int(input("Enter amount"))
    deposit_amount=int(a)+deposit
    sql1="UPDATE acccreate SET depositammount ='"+str(deposit_amount)+"' WHERE  accountno='"+str(acc)+"'"
    mycursor.execute(sql1)
    mydb.commit()
    
    print("Amount Deposited :",deposit_amount)
    print("Your amount succesfully deposited")
    print(mycursor.rowcount, "record(s) affected")

  
def amount_withdraw():
    acc=int(input("Enter account number: "))
    sql="select depositammount from acccreate where accountno='"+str(acc)+"'"
    mycursor.execute(sql)
    myresult = mycursor.fetchone()
    mydb.commit()
    a=myresult[0]
    print("Available amount:")
    print(a)
    Amount=int(input("Enter amount to be withdraw"))
    deposit_amount=int(a)-Amount
    if (deposit_amount<0):
        print("Insufficient balance")
        print("Please add some amount first")
    else:
        sql="UPDATE acccreate SET depositammount ='"+str(deposit_amount)+"' WHERE  accountno='"+str(acc)+"'"
        mycursor.execute(sql)
        mydb.commit()
        print("Amount withdraw succesfully")
        print("Remaing balance",deposit_amount)
        print(mycursor.rowcount, "record(s) affected")
        
        
def modify_account():
    acc=int(input("Enter account number: "))
    sql="select * from acccreate where accountno='"+str(acc)+"'"
    mycursor.execute(sql)
    myresult = mycursor.fetchone()
    mydb.commit()
    a=myresult[0]
    b=myresult[1]
    c=myresult[2]
    d=myresult[3]
    print("Holder Name: ")
    print(a)
    print("account no: ")
    print(b)
    print("Phone: ")
    print(c)
    print("Deposit Ammount: ")
    print(d)
    print("enter for change:   ")
    Holder_name=input("Enter Name")
    mobile_no=int(input("Enter mobile number(10 digits )"))
    mob=str(mobile_no)
    if (len(mob)<10):
        print("Enter valid mobile number")
        print("Start again this process for security purpose")
        ch=int(input("choose number"))
    
    deposit=int(input("Enter amount to be deposit"))
    sql="UPDATE acccreate SET username ='"+Holder_name+"', phone ='"+mob+"', depositammount ='"+str(deposit)+"' WHERE  accountno='"+str(acc)+"'"
    print(sql)
    mycursor.execute(sql)
    mydb.commit()
    print(mycursor.rowcount, "record(s) affected")

def show_account():
    acc=int(input("Enter account number: "))
    sql="select * from acccreate where accountno='"+str(acc)+"'"
    mycursor.execute(sql)
    myresult = mycursor.fetchone()
    mydb.commit()
    a=myresult[0]
    b=myresult[1]
    c=myresult[2]
    d=myresult[3]
    print("**********************************")
    print(" Holder Name:     ",a)
    print("---------------------------------")
    print(" Account no:      ",b)
    print("---------------------------------")
    print(" Phone:           ",c)
    print("---------------------------------")
    print(" Deposit Ammount: ",d)
    print("**********************************")
    
    


while(1):
    main_menu()
    ch=int(input(" Enter Number: "))
    if ch==1:
        open_account()
    elif ch==2:
        deposit_amount()
    elif ch==3:
        amount_withdraw()
    elif ch==4:
        modify_account()
    elif ch==5:
        show_account()
    elif ch==6:
        print("THANKS YOU FOR USING BANK....")
        break
    else:
        print("Invalid syntax")
        ch=int(input("Enter Number: "))

     

     
    
