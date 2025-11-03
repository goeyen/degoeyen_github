"""
by: Alexander de Goeyen

Modulo I - CENFOTEC: Fundamentos de Python
    - Laboratorio II

Se tiene que:
1) Función que reciba un número y retorne True si el numero es par y False si es impar.
2) Función que reciba un número y retorne True si el numero es primo y False si no es primo.
3) Utilizar la función anterior para hacer otra función que retorne la cantidad de números primos entre 2 números.
4) Utilizar la Función de print para imprimir en pantalla el resultado de ejecutar la función anterior para encontrar la cantidad de números primos entre 0 y 100
"""

# Package to be used to for the logic of the prime list creation.
import math
# Importing time for prettier prompts i.e. better "UI".
import time

prime_numbers = []
# Range defined as 2 to 100 as per the professor.
rangeStart = 2
rangeEnd = 101
# Loop for the creation of my prime-numbers list.
for n in range (rangeStart, rangeEnd):
    is_prime = True
    for numTest in range(2, int(math.sqrt(n)) + 1):
        if n % numTest == 0:
            is_prime = False
            break
    if is_prime:
        prime_numbers.append(n)

# Starting my class Lab2 to incoporate required features.
class Lab2:

    # Class-level variable for re-use within different functions.
    numOne = None

    print("""
The first feature of this app will ask you for a WHOLE number and:
    1) Tell you if the number is par.
    2) And if it is prime.
""")
    
    time.sleep(1.5)
# 1) Creation of our first method to define if int input is par (i.e. module = 0).
    @staticmethod
    def ispar():
        while True:
            try:
                Lab2.numOne = int(input("\nGive me a number, I will tell you if its par: "))
                break
            except ValueError:
                print("You did not enter a valid whole number input. Try again.\n")
        numOneIsPar = (Lab2.numOne % 2)
        if numOneIsPar == 0:
            time.sleep(0.7)
            print("\n   It is par !")
            return True
        else:
            time.sleep(0.7)
            print("\n   It is not par :' )")
            return False

# 2) Creation of a function to tell if a number is prime. I will be checking the User input to the prime list.
    @staticmethod
    def isprime():
        numOne = Lab2.numOne
        if numOne in prime_numbers:
            time.sleep(1)
            print(f"      ... and {Lab2.numOne} is prime !!!")
            return True
        else:
            time.sleep(1)
            print(f"      ... and {Lab2.numOne} is NOT prime </3...")
            return False

# 3/4) The next feature will ask for two inputs to create a range, and provide a list of par and prime numbers within it (including inputs).
    @staticmethod
    def rangeNums():
        time.sleep(1.5)
        print("""
Next: Provide me with two WHOLE numbers to create a range between 1 and 100 and thereafter I will:
    - Give you a list of all par numbers within your range.
    - Give you a list of all prime numbers within your range.
\n""")
        conditionalRange = range(1, 101)
        while True:
            time.sleep(2)
            try:
                nRangOne = int(input("Give me your first number: "))
                if nRangOne not in conditionalRange:
                    print(f"... your input {nRangOne} is not within the 1 to 100 range. Try again.\n")
                    continue
                break
            except ValueError:
                print(f"Your first input is not a valid whole number. Tray again.\n")
        
        while True:
            time.sleep(0.9)
            try:
                nRangTwo = int(input("\nGive me your second number: "))
                if nRangTwo not in conditionalRange:
                    print(f"{nRangTwo} is not within the 1 to 100 range, try again.")
                    continue
                elif nRangTwo < nRangOne:
                    print(f"{nRangTwo} is lower than {nRangOne} and the range is not logical. Try again.")
                    continue
                break
            except ValueError:
                print(f"Your second input is not a valid whole number. Tray again.\n")
        
        time.sleep(1)
        parNumsList = []
        for rangePar in range(nRangOne, nRangTwo+1):
            if rangePar % 2 == 0:
                parNumsList.append(rangePar)
        print(f"\nYour list of par numbers between {nRangOne} and {nRangTwo} is: {parNumsList}")
        
        time.sleep(0.5)
        primeNumList = []
        for rangePrime in range(nRangOne, nRangTwo+1):
            if rangePrime in prime_numbers:
                primeNumList.append(rangePrime)
        print(f"\nYour list of prime numbers between {nRangOne} and {nRangTwo} is: {primeNumList}\n")

    @classmethod
    def runLab2(cls):
        cls.ispar()
        cls.isprime()
        cls.rangeNums()

Lab2.runLab2()