import Arithmatic

def main():
    Value1 = int(input("Enter First No.: "))
    Value2 = int(input("Enter Second No.: "))
    
    Ans = Arithmatic.Addition(Value1,Value2)
    print("Additin is: ",Ans)
    
    Ans = Arithmatic.Substraction(Value1,Value2)
    print("Substraction is: ",Ans)
    
    
#main()
if __name__ == "__main__":
   main() 