def main():
    Data = []
    Size = int(input("Enter number of elements:"))
    print("Please Enter the Elements:")
    for i in range(Size):
        No = int(input())
        Data.append(No)
    sum = 0
    for x in Data:
        sum = sum + x
    print("Summasion is:", sum)
#Starter
if __name__ == "__main__":
   main() 