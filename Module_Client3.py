from Arithmatic import Addition, Substraction                                                                                                                
def main():
    Value1 = int(input("Enter First No.: "))
    Value2 = int(input("Enter Second No.: "))
    
    Ans = Addition(Value1,Value2)
    print("Additin is: ",Ans)
    
    Ans = Substraction(Value1,Value2)
    print("Substraction is: ",Ans)
    
    
#main()
if __name__ == "__main__":
   main() 