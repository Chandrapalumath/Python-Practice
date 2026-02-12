import sys
import gc

class A:
    pass
    # d=0
    # def __init__(self,x):
    #     self.x = x
    # def p(self):
    #     print(self.x)
        
    # @staticmethod
    # def adsf():
    #     print("?dfadsf")

    # @classmethod
    # def adsf(cls):
    #     print(cls.d)
    #     print("?dfadsf")
# del A
referrers = gc.get_referrers(A)
print(sys.getrefcount)
for referrer in referrers:
    print(f"- Referrer type: {type(referrer)}")
print(referrers)
print(id(A))
