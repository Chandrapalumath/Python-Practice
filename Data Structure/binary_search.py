class BinarySearch:
    def __init__(self):
        self.array = []

    def add(self, *args):
        self.array.extend(args)
        self.array.sort()

    def find(self, val):
        low = 0
        high = len(self.array) - 1
        while low<=high:
            mid = (low+high)//2
            if self.array[mid] == val:
                return f"Found and index {mid}"
            
            elif self.array[mid] > val:
                high = mid-1
            
            else:
                low = mid+1

        return f"Not Found"
    
bs = BinarySearch()
bs.add(1,3,8,3,6,9,2,5,6,0)

print(bs.find(3))
print(bs.find(7))        