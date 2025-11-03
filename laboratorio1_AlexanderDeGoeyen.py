"""
by: Alexander de Goeyen

"Deberá crear un programa que solicite 2 números al usuario y realice la suma, resta, multiplicación, división, división entera, módulo y potencia de ambos números y los imprima en pantalla."
- El nombre del archivo del laboratorio debe ser laboratorio1_nombre_estudiante.py !!!!!!!!!!
"""


# Import visuals for GUI creation.
import tkinter.messagebox as popUp

# Introduction for the User.
popUp.showinfo("Calculator", "This app will show you basic arigmethics of two numers of your choice.")

# Define the two variables to be used, and methods.
class Calc:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
## Addition
    def addCalc(self):
        return self.num1 + self.num2
## Subtraction
    def subtracCalc(self):
        return self.num1 - self.num2
## Multiplication
    def multiCalc(self):
        return self.num1 * self.num2
## Division
    def diviCalc(self):
        if self.num2 == 0:
            return "***Error (division by zero)***"
        return self.num1 / self.num2
## Division for Integer Result
    def divi_interCalc(self):
        if self.num2 == 0:
            return "***Error (division by zero)***"
        return self.num1 // self.num2
## Modulus
    def moduCalc(self):
        if self.num2 == 0:
            return "***Error (modulus by zero)***"
        return self.num1 % self.num2
## Exponentiation
    def powerofCalc(self):
        return self.num1 ** self.num2


# Importing module for pop-up inputs.
import tkinter.simpledialog as simpDial
## User Inputs + Destroy Program if User clicks cancel.
input_num1 = simpDial.askfloat("Number 1", "Give me your first number.")
if input_num1 is None:
    raise SystemExit()

input_num2 = simpDial.askfloat("Number 2", "Give me your second number to add to the first one.")
if input_num2 is None:
    raise SystemExit()


# Instance creation
calc = Calc(input_num1, input_num2)


# Because we are .2f formatting, if div0-error happens, "results" will break. I am creating a fix with a conditional here.
## Division div0-error fix.
if isinstance(Calc.diviCalc(calc), str):
    division_line = f"Result of Division = {Calc.diviCalc(calc)}\n"
else:
    division_line = f"Result of Division = {Calc.diviCalc(calc):.2f}\n"
## Division integer div0-error fix.
if isinstance(Calc.divi_interCalc(calc), str):
    interdivision_line = f"Result of integer Division = {Calc.divi_interCalc(calc)}\n"
else:
    interdivision_line = f"Result of integer Division = {int(Calc.divi_interCalc(calc))}\n"
## Modulus integer div0-error fix.
if isinstance(Calc.moduCalc(calc), str):
    modulus_line = f"Result of Modulus = {Calc.moduCalc(calc)}\n"
else:
    modulus_line = f"Result of Modulus = {Calc.moduCalc(calc):.2f}\n"


# Build results string
results = (
    f"Your numbers were {input_num1} and {input_num2}\n"
    f"Result of Addition = {Calc.addCalc(calc):.2f}\n"
    f"Result of Subtraction = {Calc.subtracCalc(calc):.2f}\n"
    f"Result of Multiplication = {Calc.multiCalc(calc):.2f}\n"
    f"{division_line}"
    f"{interdivision_line}"
    f"{modulus_line}"
    f"Result of Power = {Calc.powerofCalc(calc):.2f}"
)


# Show user their results.
popUp.showinfo("Your results", results)
