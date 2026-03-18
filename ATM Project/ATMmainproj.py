from Atmmenu import Atmmenuu
from AtmExcept import WithDrawError,DepositError,InsufFundError
from Atmoperation import deposit,Withrawl,chkblance
while(True):
    try:
        Atmmenuu()
        ch=int(input("Enter your choice:"))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositError:
                    print("\tDont enter zero or negative value for Deposit")
            case 2:
                try:
                    Withrawl()
                except WithDrawError:
                    print("\tDON'T ENTER ZERO OR -VE VALUES FOR withdraw Operations")
                except InsufFundError:
                    print("\tUR Account Does not Contain Suff. Funds")
            case 3:
                chkblance()
            case 4:
                print("\tThank you for using this program")
                break
            case _:
                print("\tYour selection of operation is wrong try again try again")
    except ValueError:
        print("\tDon't Enter alnums,strs and symbols for Choice-try again")



