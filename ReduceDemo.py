from functools import reduce

def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No+1

def Addition(A, B):
    return A+B
def main():
    Data = [1, 2, 3, 4, 5, 6]
    
    print("Input Data:",Data)
    
    FData = list(filter(CheckEven, Data))
    
    print("Data After Filter:",FData)
    
    Mdata = list(map(Increment, FData))
    
    print("Data After Map:",Mdata)
    
    RData = reduce(Addition, Mdata)
    
    print("Data After Reduce:",RData)
        
if __name__=="__main__":
    main()