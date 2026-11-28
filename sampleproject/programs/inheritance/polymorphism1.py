class Payment:
    def pay(self):
        print("The Payment can be done using Cash Payment!!")

class PhonePe(Payment):
    def pay(self):
        print("The Payment can be done using PhonePe Payment!!")

class GooglePay(Payment):
    def pay(self):
        print("The Payment can be done using Google Pay Payment!!")

class NetBanking(Payment):
    def pay(self):
        print("The Payment can be done using Net Banking Payment!!")


pay=Payment()
pay.pay()

phonepe=PhonePe()
googlepay=GooglePay()
netbanking=NetBanking()

pay=phonepe
pay.pay()

pay=googlepay
pay.pay()

pay=netbanking
pay.pay()
