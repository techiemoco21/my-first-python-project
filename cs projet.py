import mysql.connector as sql
import random
mycon=sql.connect(host='localhost',user='root',passwd='haplaak',database='bank2')
cursor=mycon.cursor()    

def createAccount():
    accno=random.randint(10000000,99999999)
    name=input("\nenter account holder's name:")
    acctype=input("enter the type of account[C/S]:")
    acctype=acctype.upper()
    deposit=int(input("enter the initial amount(>=500 for saving and >=1000 for current:"))
    print("\naccount created")
    print("\naccount number:",accno)
    print('\n')
    data="Insert into data values({},'{}','{}',{},{})".format(accno,name,acctype,deposit,deposit)
    cursor.execute(data)
    mycon.commit()
   

def acnames():
    allnames="select name from data"
    cursor.execute(allnames)
    listofnames=cursor.fetchall()
    if listofnames:
        for i in range(len(listofnames)):
            list_tup=listofnames[i]
            for j in list_tup:
                print(list_tup[0])
    else:
        print("no records to display")
    

def displayAll():
    alldet="select * from data"
    cursor.execute(alldet)
    details=cursor.fetchall()
    if details:
        print(details)
    else:
        print("no records to display")
    
    
def displayBal(accno):
    accbalstr="select balance from data where accno={}".format(accno)
    cursor.execute(accbalstr)
    bal=cursor.fetchone()
    print(bal[0])
    
def deposit(accno):
    amount=int(input("enter the amount to deposit:"))
    depstr="update data set balance=balance+{} where accno={}".format(amount,accno)
    cursor.execute(depstr)
    mycon.commit()
    print("\nyour account balance has been updated successfully")
    
def withdraw(accno):
    accbalstr="select balance from data where accno={}".format(accno)
    cursor.execute(accbalstr)
    bal=cursor.fetchall()
    amount=input("enter the amount to withdraw:")
    z=str(bal[0])
    if amount<z:
        print("\nyou don't have enough balance")
    else:
        withstr="update data set balance=balance-{} where accno={}".format(amount,accno)
        cursor.execute(withstr)
        mycon.commit()
        print("\namount has been withdrawn and balance has been updated successfully")
        
def deleteAccount(accno):
    accbalstr="select balance from data where accno={}".format(accno)
    cursor.execute(accbalstr)
    bal=cursor.fetchone()
    if bal:
         delstr="delete from data where accno={}".format(accno)
         cursor.execute(delstr)
         mycon.commit()
         print("\naccount closed")
    else:
      print("\nAccount not found")
    
def modifyAccount(accno):
    cha=''
    accbalstr="select balance from data where accno={}".format(accno)
    cursor.execute(accbalstr)
    bal=cursor.fetchone()
    if bal:
        while not(cha=='1' or cha=='2' or cha=='3'):
            print("\nTo modify your account details such as name,type,deposit...enter the respective no. for each option:")
            print("\n1.Name\n2.Account type[C/S]\n3.Deposit amount\n")
            cha=input("enter 1,2,3:")
            
            if cha=="1":
              nname=input("\nenter new name:")
              nnamestr="update data set name='{}' where accno={}".format(nname,accno)
              cursor.execute(nnamestr)
              mycon.commit()
              print("\nname has been updated")
            
            elif cha=="2":
                acctype=''           
                acctype=input("\nenter new type[C/S]:")
                acctype=acctype.upper()
                if(acctype=='S' or acctype=='C'):
                    acctypestr="update data set acctype='{}' where accno={}".format(acctype,accno)
                    cursor.execute(acctypestr)
                    mycon.commit()
                    print("\nAccount type has been updated")
                else:
                   print("wrong character")
                        
            
            elif cha=="3":
              ndep=input("\nenter deposit amount:")
              ndepstr="update data set balance='{}' where accno={}".format(ndep,accno)
              cursor.execute(ndepstr)
              mycon.commit()
              print("\ndeposit amount has been updated")
            else:
               print("\n\ninvalid choice")
    else:
        print("\n\nAccount not found")
    
#START OF THE MAIN PROGRAM
ch=""
while ch=="1"or"2"or"3"or"4"or"5"or"6"or"7"or"8"or"9":
    print("\n\n---MAIN MENU---\n")
    print("1.NEW ACCOUNT")
    print("2.DEPOSIT AMOUNT")
    print("3.WITHDRAW AMOUNT")
    print("4.BALANCE ENQUIRY")
    print("5.ALL ACCOUNT HOLDER LIST")
    print("6.CLOSE AN ACCOUNT")
    print("7.MODIFY AN ACCOUNT")
    print("8.VIEW COMPLETE BANK DETAILS OF ALL ACCOUNT HOLDERS")
    print("9.EXIT")
    ch=input("select your option(1-9):")
    if ch=="1":
        createAccount()
    elif ch=="2":
        accno=int(input("\nenter the account number"))
        deposit(accno)
    elif ch=="3":
        accno=int(input("\nenter the account number"))
        withdraw(accno)
    elif ch=="4":
        accno=int(input("\nenter the account number"))
        displayBal(accno)
    elif ch=="5":
        print('\n')
        acnames()
    elif ch=="6":
        accno=int(input("\nenter the account number"))
        deleteAccount(accno)    
    elif ch=="7":
        accno=int(input("\nenter the account number"))
        modifyAccount(accno)    
    elif ch=="8":
        print('\n')
        displayAll()
    elif ch=="9":
        print("\nThanks for using our Bank Managemnt system\n\n")
        
    else:
        print("invalid choice")
        
#END OF PROGRAM      
                    
    
    
