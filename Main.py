# Varibles

import random, time
SYMBOLS = ["🍒", "🍋", "🔔", "⭐", "💎"]
balance = 100
milkcounter = 0
supercoolbool = False

# Functions

def gamble():
    return [random.choice(SYMBOLS) for _ in range(3)]

def winning(spin, bet):
    global balance
    if spin == "🍒🍒🍒":
        return bet * 99
    elif spin == "🔔🔔🔔":
        balance = 0
    elif spin[0] == spin[1] == spin[2]:
        return bet * 5
    elif spin[0] == spin[1] or spin[0] == spin[2] or spin[1] == spin[2]:
        return bet * 3
    else:
        return 0

def gamble2():
    global balance
    while True:
        try:
            bet = int(input("enter how much you want to bet: "))
            if bet > balance:
                bet = balance
                break
            elif bet <= 0:
                print("INVALID INPUT, CANT INPUT BELOW ONE DOLLAR")
            else:
                break
        except ValueError:
            print("INVALID INPUT, ONLY INPUT INTEGERS")
    spin = gamble()
    winnings = winning(spin, bet)
    print("--------------------------------------------------------------------------------")
    print("Spining...")
    time.sleep(1)
    print(spin[0])
    time.sleep(1)
    print(spin[1])
    time.sleep(1)
    print(spin[2])
    balance += winnings
    balance -= bet
    print("--------------------------------------------------------------------------------")
    if winnings > 0:
        print("you won, " + str(winnings))
    elif winnings == 0:
        print("you lost")
    print("your balance is now, " + str(balance))
    print("--------------------------------------------------------------------------------")

# Start of Game

print("""--------------------------------------------------------------------------------                                                        
    ▀█▀ █░█ █▀▀ █▀ █░░ █▀█ ▀█▀ █▀▄▀█ ▄▀█ █▀▀ █░█ █ █▄░█ █▀▀
    ░█░ █▀█ ██▄ ▄█ █▄▄ █▄█ ░█░ █░▀░█ █▀█ █▄▄ █▀█ █ █░▀█ ██▄""")
time.sleep(1)
while True:
    print("""--------------------------------------------------------------------------------
    1) Start
    2) 67
    0) Exit
--------------------------------------------------------------------------------
    """)
    userinput = input("Please input a choice: ").strip().lower()
    if userinput == "1" or userinput == "start":
        print("\n--------------------------------------------------------------------------------")
        break
    elif userinput == "2" or userinput == "67":
        print("""--------------------------------------------------------------------------------
    $$$$$$    $$$$$$$$ 
    $$  __$$   ____$$  |
    $$ /   __|    $$  / 
    $$$$$$$      $$  /  
    $$  __$$    $$  /   
    $$ /  $$ | $$  /    
     $$$$$$  |$$  /     
      ______/  __/              """)
    elif userinput == "0" or userinput == "exit":
        exit()
    else:
        print("invalid input")

print("""You wake up hung over in front of a slot machine with one hundred dollars
you decide to use your one hundred dollars to gamble...""")
time.sleep(1)
print("--------------------------------------------------------------------------------")

# Start of Core Game

while True:
    userinput1 = input("Input what you want to do:\n 1) Gamble\n 2) Leave\n").strip().lower()
    if userinput1 == "1" or userinput1 == "gamble":
        gamble2()
        if balance <= 0:
            time.sleep(2)
            print("You ran out of money...")
            time.sleep(3)
            print("The manager walks up to you...")
            time.sleep(3)
            print("He writes your name in the death note as he says your poor...")
            time.sleep(3)
            exit()
        elif balance >= 1000000:
            time.sleep(2)
            print("You have so much money...")
            time.sleep(3)
            print("The 67 monster sniffs out that you have over one million so he steals it from you...")
            time.sleep(3)
            print("You no longer have any money...")
            time.sleep(3)
            print("The manager walks up to you...")
            time.sleep(3)
            print("He explodes then you explode...")
            time.sleep(3)
            exit()
    elif userinput1 == "2" or userinput1 == "leave":
        print("--------------------------------------------------------------------------------")
        print("""You get up from the slot machine and notice your legs are weak, 
making it harder to walk.\n""")
        print("""You look around and see bathrooms, a bar, stairs, an ATM, and the exit""")
        print("--------------------------------------------------------------------------------")
        while True:
            userinput2 = input("Input where you want to go:\n 1) Bathrooms\n 2) Bar\n 3) Stairs\n 4) ATM \n 5) Exit\n 6) Slot Machine\n").strip().lower()
            print("--------------------------------------------------------------------------------")
            if userinput2 == "1" or userinput2 == "bathrooms":
                while True:
                    userinput3 = input("Input what bathroom you want to enter:\n 1) Boys\n 2) Girls\n 3) Back\n").strip().lower()
                    if userinput3 == "1" or userinput3 == "boys":
                        print("You enter the boys bathroom")
                        time.sleep(1)
                        print("you see a guy in the corner")
                        time.sleep(1)
                        usedtoilet = False
                        washedhands = False
                        while True:
                            print("--------------------------------------------------------------------------------")
                            userinput4 = input("Input what you want to do:\n 1) Toilet\n 2) Sink\n 3) Guy\n 4) Leave\n").strip().lower()
                            if userinput4 == "1" or userinput4 == "toilet":
                                print("You use the toilet")
                                usedtoilet = True
                            elif userinput4 == "2" or userinput4 == "sink":
                                print("You wash your hands in the sink")
                                if usedtoilet == True:
                                    washedhands = True
                            elif userinput4 == "3" or userinput4 == "guy":
                                print("You walk up to the guy")
                                time.sleep(2)
                                print("He says to pull his finger")
                                time.sleep(2)
                                print("You pull his finger")
                                time.sleep(2)
                                print("He farts")
                            elif userinput4 == "4" or userinput4 == "leave":
                                if usedtoilet == True and washedhands == False:
                                    time.sleep(1)
                                    print("You didnt wash your hands after using the toilet...")
                                    time.sleep(3)
                                    print("You explode...")
                                    time.sleep(3)
                                    exit()
                                else:
                                    break
                            else:
                                print("Invalid Input")
                    elif userinput3 == "2" or userinput3 == "girls":
                        print("--------------------------------------------------------------------------------")
                        print("""⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⡴⠞⠛⠉⠀⠊⡐⠳⣣⡀⠀⣠⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠶⠁⠄⠀⠀⠀⠀⠀⠈⢶⠰⠞⠃⣐⣞⠛⠲⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⣪⣋⠀⠤⠀⠀⠀⠀⠀⠀⠀⠀⠠⠒⠩⢥⠒⢝⠬⣪⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⣰⠁⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠘⠭⣳⣺⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣱⠃⠀⠀⠀⠀⠀⠀⠀⠀⠠⡀⠀⠀⠀⠀⢀⣀⣛⡋⢉⣉⡓⢺⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡿⡆⠀⠀⠀⠀⠀⠀⡠⢈⠀⡀⠂⠈⣁⣀⡉⠭⠠⡶⣶⣷⣿⣿⣅⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢳⠀⡀⠀⠀⣀⢤⣠⣉⣨⡙⠒⣶⠚⢿⣉⣂⣡⣄⡀⠿⣿⣿⣿⣝⢏⢆⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⡠⢐⣩⠕⢊⢽⣭⢽⣿⣷⣿⠈⢛⣫⢭⣥⢈⠉⠢⣫⣹⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢈⣥⣾⣿⠏⠠⣿⡌⠉⠀⢩⢿⠊⠀⣮⡀⠀⠉⠀⢳⣤⣻⠛⣻⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡞⣿⠉⣿⠀⠀⠈⠀⣠⠒⣍⣼⠀⠀⡢⠙⠢⡀⠀⠁⠀⡻⣍⢡⢿⡛⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⢸⣿⡄⢠⢄⠢⢀⠊⠑⠐⢻⠞⠒⠒⣇⠁⠢⢀⠀⢠⢜⠧⣌⠃⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢣⢻⢷⡌⡉⢺⣦⠀⠀⠀⢄⣮⣦⣴⢫⠆⠀⠐⠑⣵⣒⠩⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠑⠢⠿⠬⢴⡿⠀⢀⣴⡿⠏⠄⠜⠷⣎⠢⡀⠈⣻⠿⠋⠀⠀⠀⡃⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣵⡂⢳⣀⠴⠶⠷⠾⠦⣌⠃⠘⢊⠿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⠃⢙⡷⢸⣶⢶⣞⠉⠈⡣⠀⣸⡇⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⢧⡘⠈⠀⠀⠀⠀⠈⠙⠄⣀⠝⢧⠄⠀⠀⠀⢠⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡴⢣⢎⠳⢦⣀⣠⣦⣀⣔⡥⠞⠁⠀⣹⡨⣄⡂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠹⡝⣹⠁⠀⠀⠐⠫⠿⠛⠋⠀⠀⠀⢠⢿⣏⠿⣮⡆⡤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡆⢀⠞⣸⡇⠋⠀⠀⠀⠐⢄⠀⠀⠀⠀⠀⠀⠎⣾⠸⣄⣪⡽⢧⡁⢀⡀⠀⠀⠀⠀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢂⣠⡞⡀⠊⡐⢹⡰⡀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⣎⢲⢸⢆⠫⡁⠫⡢⣳⡄⢢⣴⠄⣀⡀⠀⠀⠀
        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⣴⣼⣿⡏⣠⡥⡸⢆⣚⣧⠡⡀⠀⢀⡀⠀⠀⠀⡀⠀⢔⠿⠇⣼⠒⢾⡮⣾⠋⠹⢷⠀⠱⣍⢸⠽⢷⣄⠀
        ⠀⠀⠀⠀⠀⢀⣠⣄⢄⠲⣿⣄⣱⣾⣒⠇⡹⢳⣰⢚⠉⠡⠉⠚⠃⠈⠢⠦⠊⠀⠀⠀⠀⠉⢈⡄⠀⢠⠈⠲⣄⣷⣇⢀⢛⡃⠀⣤⢜⣵
        ⠀⠀⠀⣀⣤⢳⢾⣦⣰⠀⡿⣝⠣⢳⡀⠀⣷⠈⠂⢸⠀⠀⠡⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⢹⠀⠀⢸⡆⠀⡟⢻⣗⣾⢦⢀⡄⢸⣷⣜
        ⠀⠀⠴⣿⣻⢯⡎⡇⢪⡦⠿⣿⣿⠿⣯⡇⠈⡇⠘⠀⡀⠀⠀⠠⡀⠀⠀⠀⠀⠀⠀⠀⡀⠀⣸⠄⠀⡏⣿⠀⣿⣿⡿⢫⣼⡟⢻⣾⣿⣿
        ⠀⡮⡸⠯⣿⣫⠿⡈⡌⣿⡅⢹⣿⣆⠘⣇⢠⠘⡄⡄⡇⠀⠀⠀⠐⡄⠀⠀⠀⠀⠀⠔⠀⠀⣿⠀⣼⣷⢿⠆⢻⡿⡇⠘⣟⣷⠬⣯⣿⣿
        ⠈⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠈⠉⠈⠁⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠁⠉⠉⠉⠉⠉⠉⠁⠀⠉⠉⠉⠉⠉⠉""")
                        print("--------------------------------------------------------------------------------")
                    elif userinput3 == "3" or userinput3 == "back":
                        break
                    else:
                        print("Invalid Input")
            elif userinput2 == "2" or userinput2 == "bar":
                print("You walk up to the bar")
                time.sleep(2)
                while True:
                    userinput4 = input("The bartender asks what you want:\n 1) Milk\n 2) Milk\n 3) Milk\n 4) Leave\n").lower().strip()
                    if userinput4 == "1" or userinput4 == "2" or userinput4 == "3" or userinput4 == "milk":
                        print("--------------------------------------------------------------------------------")
                        print("You drink the milk")
                        milkcounter += 1
                        if milkcounter == 3:
                            time.sleep(2)
                            print("You drank too much milk...")
                            time.sleep(3)
                            print("You pass out...")
                            time.sleep(3)
                            exit()
                    elif userinput4 == "4" or userinput4 == "leave":
                        break
            elif userinput2 == "3" or userinput2 == "stairs":
                print("You walk up the stairs")
                time.sleep(2)
                print("--------------------------------------------------------------------------------")
                time.sleep(2)
                print("You get to the 2nd floor and see nothing")
                time.sleep(3)
                print("You explode")
                time.sleep(3)
                exit()
            elif userinput2 == "4" or userinput2 == "atm":
                print("You walk up to the atm and it asks you for your card...")
                time.sleep(2)
                print("You input 4986 3698 3986 4981 for the card number but it asks for an expire date and pin...")
                time.sleep(3)
                print("You input 01/29 for the exasperation date and 784 for the pin...")
                time.sleep(3)
                print("Magically all $67 in you bank account disappear...")
                time.sleep(3)
                print("you explode from being too poor...")
                time.sleep(3)
                exit()
            elif userinput2 == "5" or userinput2 == "exit":
                print("You walk to the exit...")
                time.sleep(3)
                print("You open the door...")
                time.sleep(3)
                if supercoolbool == False:
                    print("""You wake up hung over in front of a slot machine with one hundred dollars
                    you decide to use your one hundred dollars to gamble...""")
                    time.sleep(1)
                    print("--------------------------------------------------------------------------------")
                    supercoolbool = True
                    break
                elif supercoolbool == True:
                    print("The manager walks up to you...")
                    time.sleep(3)
                    print("He says, why are you trying to leave...")
                    time.sleep(3)
                    print("You explode")
                    time.sleep(3)
                    exit()
            elif userinput2 == "6" or userinput2 == "slot machine":
                break
            else:
                print("Invalid Input")
    else:
        print("Invalid Input")