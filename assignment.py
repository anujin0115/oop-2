# All attributes must be PRIVATE: self.__Name
# Each exercise is a separate class. Write each class under its comment.


# Exercise 1
class Player:
    def __init__(self, pName):
        self.__Name=pName
        self.__Score=0
    def GetName(self):
        return self.__Name
    def GetScore(self):
        return self.__Score
    def AddPoints(self,pPoints):
        self.__Score+=pPoints

# Exercise 2
class Product:
    def __init__(self, pName, pPrice, pStock):
        self.__Name=pName
        self.__Price=pPrice
        self.__Stock=pStock
    def GetName(self):
        return self.__Name
    def GetPrice(self):
        return self.__Price
    def GetStock(self):
        return self.__Stock
    def SetPrice(self,pPrice):
        if pPrice>0:
            self.__Price=pPrice
            return True
        else:
            return False
    def SetStock(self,pStock):
        if pStock>=0:
            self.__Stock=pStock
            return True
        else:
            return False

# Exercise 3
class User:
    def __init__(self, pUsername, pPassword):
        self.__Username=pUsername
        self.__Password=pPassword
    def GetUsername(self):
        return self.__Username
    def CheckPassword(self,pAttempt):
        if self.__Password==pAttempt:
            return True
        else:
            return False
    def SetPassword(self, pOldPassword, pNewPassword):
        if len(pNewPassword)>=8 and self.__Password==pOldPassword:
            self.__Password=pNewPassword
            return True
        else:
            return False
# Exercise 4
class Clock:
    def __init__(self):
        # Write your code here
        pass
