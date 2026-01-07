from tkinter import ttk
import tkinter as tk
def vehiculeSpeed(value):
    vehicleSpeed = int(value) * 220 / 100
    speedValue.set(vehicleSpeed)

def sendGas(value):
    print(f"Gas is pressed at {int(value)} %")
    vehiculeSpeed(value)

leftSignalActive = False
rightSignalActive = False
carUnlocked = False

def unlockCar():
    global carUnlocked
    if not carUnlocked:
        carUnlocked = True
        locked.config(text="Le véhicule est déverouillé")
def lockCar():
    global carUnlocked
    if carUnlocked:
        carUnlocked = False
        locked.config(text="Le véhicule est Verouillé")




def leftActive():
    global leftSignalActive,rightSignalActive
    if not leftSignalActive or rightSignalActive:
        leftSignalActive = True
        rightSignalActive = False
        signalState.config(text="Left Signal active 🚗")

def rightActive():
    global leftSignalActive,rightSignalActive
    if not rightSignalActive or leftSignalActive:
        rightSignalActive = True
        leftSignalActive = False
        signalState.config(text="Right Signal active 🚗")
def noSignal():
    global leftSignalActive,rightSignalActive
    leftSignalActive = False
    rightSignalActive= False
    signalState.config(text="No Blinker in use")


root = tk.Tk()
root.title("Car Simulator")
root.geometry("500x800")
root.configure(bg="#FFFFFF")

canvas = tk.Canvas(root , width=500 , height=100)
canvas.pack()

leftcircle = canvas.create_oval(10,10,40,40 , fill="green")
rightcircle = canvas.create_oval(460,10,490,40 , fill="green")

label = tk.Label(root, text="Car Simulator" , font="Cambria")
label.pack(pady=10)

gazLabel = tk.Label(root,text="Gas pedal" , font=("Cambria" , 12 , "bold") , bg="white")
gazLabel.pack(pady=10)

gazSlider = tk.Scale(root , from_=0 , to=100 , orient="horizontal" , length=100 , bg="white" , command=sendGas)
gazSlider.pack(pady=10)
buttonContainer = tk.Frame(root , bg="white")
buttonContainer.pack(pady=20)

signalState = tk.Label(buttonContainer , text="No Blinker in use")
signalState.pack(pady=10)

leftSignalButton = tk.Button(buttonContainer,text="Left Signal" , command=leftActive )
leftSignalButton.pack(side="left" , padx=30)

noSignalButton = tk.Button(buttonContainer ,text="Disable blinker" , command=noSignal )
noSignalButton.pack(side="left" , padx=30)

rightSignalButton = tk.Button(buttonContainer,text="Right Signal" , command=rightActive)
rightSignalButton.pack(side="right" , padx=30)

speedText = tk.Label(root , text="Vehicule Speed :" ,font=("Cambria" , "20" , "bold") , bg="white")
speedText.pack(pady=10)

speedValue = tk.DoubleVar()
speedValue.set(0)

speedFull = tk.Label(root , textvariable=speedValue)
speedFull.pack(pady=10)

locked = tk.Label(root , text="Le véhicule est verrouillé")
locked.pack(pady=10)

lockButtonContainer = tk.Frame(root , bg="white")
lockButtonContainer.pack(pady=10)

unlockButton = tk.Button(lockButtonContainer , text="Déverrouiller" , command=unlockCar)
lockButton = tk.Button(lockButtonContainer , text="Verrouiller" , command=lockCar)
unlockButton.pack(side="left" , padx=30)
lockButton.pack(side="left" , padx=30)



root.mainloop()
print(f"clignotant gauche : {leftSignalActive}")
print(f"clignotant droit : {rightSignalActive}")
print(f"Vehicule deverouillé ? {carUnlocked}")
print(f"Vitesse vehicule : {speedValue}")

