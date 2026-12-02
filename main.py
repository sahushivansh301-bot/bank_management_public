import json
import random
import string
class bank:
    database="data.json"
    data=[]

    try:
        with open("data.json","r") as fs:
            data=json.loads(fs.read())
    except Exception as err:
        print(f"error occured as {err}")


    @classmethod
    def __update(cls):
        with open("data.json","w") as fs:
            fs.write(json.dumps(bank.data))
    def __generate_accountno():
        digits=random.choices(string.digits,k=3)
        alpha=random.choices(string.ascii_letters,k=2)
        special=random.choices("!@#$%^&*()",k=2)
        id=digits+alpha+special
        random.shuffle(id)
        return "".join(id)
    def createAccount(self):
        info={
            "name":input('enter your name:'),
            "age":int(input("enter your age:")),
            "contact":int(input("enyter your contact number:")),
            "email":input("enter your email"),
            "pin":int(input("enter pin:")),
            "account_no":bank.__generate_accountno(),
            "balance":0
        }
        if info["age"]<18 or len(str(info["pin"]))!=4:
            print("bank account cannot be created")
        else:
            print("bank account created successsfully")
            for key,values in info.items():
                print(f"{key}:{values}")
            bank.data.append(info)
            bank.__update()

    def depositeMoney(self):
        accountNo=input("enter account no:")
        pin=int(input("enter your 4 digit pin:"))
        #user_data=[i for i in bank.data if i["accountNo."]==accountNo and i["pin"]==pin]
        user_data=[]
        for i in bank.data:
            if i["account_no"]==accountNo and i["pin"]==pin:
                user_data.append(i)
            #     break
            # else:
            #     print("no such user exists...")
        if user_data==False:
            print("no such user exists")
        else:
            amount=int(input("enter amount to deposit"))
            if amount>10000 or amount<0:
                print("sorry too big amount")
            else:
                user_data[0]["balance"]+=amount
                bank.__update()
                print("money deposited successfully...")

    def withdrawMoney(self):
        accountNo=input("enter account no:")
        pin=int(input("enter your 4 digit pin:"))
        #user_data=[i for i in bank.data if i["accountNo."]==accountNo and i["pin"]==pin]
        user_data=[]
        for i in bank.data:
            if i["account_no"]==accountNo and i["pin"]==pin:
                user_data.append(i)
            #     break
            # else:
            #     print("no such user exists...")
        if user_data==False:
            print("no such user exists")
        else:
            amount=int(input("enter amount to withdraw"))
            if user_data[0]["balance"]<amount:
                print("insufficient funds")
            else:
                user_data[0]["balance"]-=amount
                bank.__update()
                print("money withdraw1 successfully...")
    def showdetails(self):
        accountNo=input("enter account no:")
        pin=int(input("enter your 4 digit pin:"))
        #user_data=[i for i in bank.data if i["accountNo."]==accountNo and i["pin"]==pin]
        user_data=[]
        for i in bank.data:
            if i["account_no"]==accountNo and i["pin"]==pin:
                user_data.append(i)
        if not user_data:
            print("no such user exists")
        else:
            for key,value in user_data[0].items():
                print(f"{key}->{value}")
       
    def Deleteuser(self):
        accountNo=input("enter account no:")
        pin=int(input("enter your 4 digit pin:"))
        user_data=[]
        for i in bank.data:
            if i["account_no"]==accountNo and i["pin"]==pin:
                user_data.append(i)
        if user_data==False:
            print("no such user  exists....")
        else:
            check=input("do you really want to delete your data")
            if check=="N" or check=="n":
                print("bypassed")
            else:
                bank.data.remove(user_data[0])
                bank.__update()
                print("user deleted successfuly")
    def updatedetails(self):
        account=input("enter account no:")
        pin=int(input("enter your pin:"))
        user=[]

        for i in bank.data:
            if i["account_no"]==account and i["pin"]==pin:
                user.append(i)
        if not user:
            print("no such user exists--")
        else:
            print("you cannot update account no and your balance...")
            print("fill the details you want to update and leave it empty if no change")
            new_info={
                "name":input("enter your name:--"),
                "pin":input("enter your pin:-"),
                "age":input("enter your age:"),
                "email":input("enter your new mail:"),
                "contact":input("enter your new contact")
            }
            if new_info["name"]=="":
                new_info["name"]=user[0]["name"]
            if new_info["pin"]=="":
                new_info["pin"]=user[0]["pin"]
            if new_info["age"]=="":
                new_info["age"]=user[0]["age"]
            if new_info["email"]=="":
                new_info["email"]=user[0]["email"]
            if new_info["contact"]=="":
                new_info["contact"]=user[0]["contact"]
            # if new_info["accountno"]==user[0]["balance"]:
            #     new_info["balance"]==user[0]["balance"]
            if type(new_info["pin"])==str:
                new_info["pin"]=int(new_info["pin"])
            if type(new_info["age"])==str:
                new_info["age"]=int(new_info["age"])
            if type(new_info["contact"])==str:
                new_info["contact"]=int(new_info["contact"])
            for i in new_info:
                if new_info[i]==user[0][i]:
                    continue
                else:
                    user[0][i]=new_info[i]
            bank.__update()
            print('details updated successfully....')
user=bank()
while True:
    print("press 1 for creating account details:")
    print("press 2 for deposite  money:")
    print("press 3 for withdraw money:")
    print("press 4 for showing account details:")
    print("press 5 for updating details")
    print("press 6 for removing records")


    choice=int(input("enter your choice:"))
    if choice==1:
        user.createAccount()
        #print(user.data)
    if choice==2:
        user.depositeMoney()
    if choice==3:
        user.withdrawMoney()
    if choice==4:
        user.showdetails()
    if choice==5:
        user.updatedetails()
    if choice==6:
        user.Deleteuser()
