def Summation(Values):
    sum = 0
    for x in Values:
        sum = sum + x
 #  print("Summasion is:", sum)
    return sum

def main():
    Data = []
    Size = int(input("Enter number of elements:"))
    print("Please Enter the Elements:")
    for i in range(Size):
        No = int(input())
        Data.append(No)
    Answer = Summation(Data)
    print("Summation is:", Answer)

#Starter
if __name__ == "__main__":
   main() 