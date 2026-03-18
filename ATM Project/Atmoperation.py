from AtmExcept import WithDrawError,DepositError,InsufFundError
bal=500.00
def deposit():
    dmpt=float(input("Enter Your Deposit Amount:"))
    if (dmpt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+dmpt
        print(f"Your Acount xxxxxxx123 is creadet with {dmpt} Amount of money")
        print("Now Acount xxxxxxx123 balence after deposit is=",bal)

def Withrawl():
    global bal
    witam=float(input("Enter Withrawl Amount:"))
    if (witam==0):
        raise WithDrawError
    else:
        if (witam+500)>bal:
            raise InsufFundError
        else:
            print(f"Your Acount xxxxxxx123 is debited with {witam} Amount of money")
            bal=bal-witam
            print("Now Acount xxxxxxx123 balence after deposit is=",bal )

def chkblance():
    print(f"Blance of your Acount xxxx123 is:{bal}")
