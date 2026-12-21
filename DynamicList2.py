def Summasion(Values):
    print("Values From Summasion Function: ", Values)
    


#main
def main():
    Data = []
    Size = int(input("Enter number of elements:"))
    print("Please Enter the Elements:")
    for i in range(Size):
        No = int(input())
        Data.append(No)
    Summasion(Data)


#Starter
if __name__ == "__main__":
   main() 