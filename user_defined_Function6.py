def Addition(No1, No2):
    Result = 0
    Result = No1 + No2
    return Result

def main():
    Value1 = int(input("Enter First No.: "))
    Value2 = int(input("Enter Second No.: "))
    
    Sum = Addition(Value1,Value2)
    
    print("Additin is: ",Sum)
    
#main()
if __name__ == "__main__":
   main() 