
# Due works. . . . .

# Game creation: NumberGuessing RPG
# High lightening the answer of coversion_calc

# 
import random
import time
import string

# functions

def starting():
    print(r"""
                    ___                ___
                   |___|              |___|       
 ______   ______    ___    ______      ___      ________     ________                                            
 |   __ \/ __   |  |   |  |   __  \   |   |    |   __   |   /  ____ /                                    
 |  |  |  |  |  |  |   |  |  |  |  |  |   |    |  |  |  |  /  /___
 |  |  |  |  |  |  |   |  |  |  |  |  |   |    |  |  |  |  \____  \                                                      
 |  |  |  |  |  |  |   |  |  |  |  |  |   |    |  |__|  |  ____/  / 
 |__|  |__|  |__|  |___|  |__|  |__|  |___|    |________| /______/  [VERSION: LIVE]                                               
                          
""")

def winbar():
    print("=" * 150)
    print(" miniOS live")
    print("=" * 150)    

def wallpaper():
    print(r"""                                                                     
                                                     _//\\_
                                                  _//      \\_     
                                               _//            \\_  
                                            _//                  \\_     
                                         _//                        \\_ 
                                       //                              \\    
                                      |\\_                            _//|  
                                      ||  \\_                      _//  ||     
                                      ||     \\_                _//     ||   
                                      ||        \\_          _//        ||       
                                      ||           \\_    _//           ||     
                                      ||              \\//              ||         
                                      ||               ||               ||
                                      ||               ||               ||
                                      ||               ||               ||
                                      ||               ||               ||                                
                                      ||               ||               ||                                                       
                                       \\_             ||             _//  
                                          \\_          ||          _//       
                                             \\_       ||       _//        
                                                \\_    ||    _//               
                                                   \\_ || _//               
                                                      \\// """)

def l():           # line break function
    print("\n")

def clrter():      # clean terminal function
    print("\n" * 9999)

def commands():
    return input("\ncommand>>> ").strip().lower()

def confirmation():
    guess = 3
    winbar()
    while True:
        l()
        user = input(" [+] Enter username: ")
        pswd = input(" [+] Enter password: ")
        print("\n" * 2)
        if user == data[0] and pswd == data[1]:
            print(" [+] Login successful.")
            clrter()
            winbar()
            wallpaper()
            window()

        guess -= 1

        if guess == 0:
            clrter()
            winbar()
            while True:
                l()
                confirm = input(" [+] Type 'A1B2C3': ")
        
                if confirm == "A1B2C3":
                    clrter()
                    confirmation()

                else:
                    clrter()
                    winbar()
                    print(" [!] Incorrect! Try again.")
        
        else:
            clrter()
            winbar() 
            print(" [!] Incorrect! Try again.")

def window():      # after login confirmation

    design()

    for value in winopts.values():
        print(f"{value}")

    command = commands()        

    while True:
        design()

        if command == "#":
            win_power()

        elif command == "1":
            win_application()
        
        elif command == "2":
            tools_opts()

        elif command not in winopts.keys():
            invalid_command()
            window()

        else:
            print("")
            break

def win_application():
    
    design()
        
    for value in apps.values():
        print(f"{value}")
    
    command = commands()

    while True:

        design()
         
        if command == "1":
            clrter()
            winbar()
            l()
            bascalc()

        elif command == "2":
            clrter()
            winbar()
            l()
            conversion_calc()

        elif command == "3":
            clrter()
            winbar()
            l()
            games_opts()

        elif command == "c":
            window()

        elif command not in apps.keys():
            invalid_command()
            win_application()

def tools_opts():
    design()

    for value in tools.values():
        print(value)

    command = commands()

    while True:
        design()

        if command == "1":
            clrter()
            winbar()
            print("Starting: Password Strength Checker. . .\n")
            time.sleep(2)
            passwordStrengthner()

        elif command == "c":
            window()
        
        elif command not in tools.keys():
            invalid_command()
            tools_opts()

def games_opts():
    design()

    for value in games.values():
        print(value)

    command = commands()

    while True:
        design()

        if command == "1":
            clrter()
            winbar()
            l()
            numguess_rpg()

        elif command == "c":
            win_application()

        elif command not in games.keys():
            invalid_command()
            win_application()
             
def win_power():
    
    design()
    
    for value in power.values():
        print(f"{value}")

    command = commands()

    while True:
    
        design()

        if command == "1":
            print("\n[#] Shutting down. . . . .")
            time.sleep(3) 
            clrter()
            starting()
            print("\n" * 15)
            time.sleep(3)
            clrter()
            exit()

        elif command == "c":
            window()

        elif command not in power.keys():
            invalid_command()
            win_power()

def design():
    clrter()
    winbar()
    wallpaper()

def invalid_command():
    l()
    input("[!] Invalid command. Press any key to continue. ^")
    
# apps' functions

# Basic Calculator [!]

def bascalc():
    print("+x" * 30)
    print(" [app] Basic Calulator")
    print("+x" * 30, "\n")
    print(" [#] Enter your mathmatical expression in '=>'.")
    print(" [#] Press 'c' to close the application.\n")
    print("+x" * 30, "\n")
    while True:
        expression = input(" => ").strip().lower()
        if expression == "c":
            win_application()
            break
        try:
            result = eval(expression) # => ---------------------------[!]
            print(f"\n  = {result} \n")
        except ZeroDivisionError:
            print("\n  [!] Error \n")
        except Exception:
            print("\n  [!] Invalid key \n")

# Conversion calc

def conversion_calc():

    def lenopt(): 
        lenopts = {"1" : "\n  [1] Inches -> Centimeters",
                "2" : "  [2] Centimeters -> Inches",
                "3" : "  [3] Feet -> Meters",
                "4" : "  [4] Meters -> Feet",
                "5" : "  [5] Miles -> Kilometers",
                "6" : "  [6] Kilometers -> Miles\n",}

        def conver(opt):
            match opt:
                case "1":
                    return inc_to_cm()
                case "2":
                    return cm_to_inch()
                case "3":
                    return ft_to_m()
                case "4":
                    return m_to_ft()
                case "5":
                    return ml_to_km()
                case "6":
                    return km_to_ml()
                case "c":
                    return convstr()
                case _:
                    print("\n [!] Invalid option")
        while True:
            print("\n   ---Length/Distance---")         
            for option in lenopts.values():
                print(option)
            print(" [ enter 'c' to close the conversion unit ]")
            conver(input(" [#] Enter conversion option: "))

    def weiopt():
        weiopts = {"1" : "\n [1] Pounds -> Kilograms",
                "2" : " [2] Kilograms -> Pounds",
                "3" : " [3] Ounces -> Grams",
                "4" : " [4] Grams -> Ounces\n"}

        def conver(opt):
            match opt:
                case "1":
                    return lbs_to_kg()
                case "2":
                    return kg_to_lbs()
                case "3":
                    return oun_to_gm()
                case "4":
                    return gm_to_oun()
                case "c":
                    return convstr()
                case _:
                    print("\n [!] Invalid option")
        while True: 
            print("\n   ---Weight/Mass---")       
            for option in weiopts.values():
                print(option)
            print(" [ enter 'c' to close the conversion unit ]")
            conver(input(" [#] Enter conversion option: "))

    def volopt():
        volopts = {"1" : "\n [1] Gallons -> Liters",
                "2" : " [2] Liters -> Gallons\n",}

        def conver(opt):
            match opt:
                case "1":
                    return gl_to_l()
                case "2":
                    return l_to_gl()
                case "c":
                    return convstr()
                case _:
                    print("\n [!] Invalid option")
        while True: 
            print("\n   ---Volume (liquid)---")          
            for option in volopts.values():
                print(option)
            print(" [ enter 'c' to close the conversion unit ]")
            conver(input(" [#] Enter conversion option: "))

    def tempopt():
        tempopts = {"1" : "\n [1] Celsius -> Fahrenheit",
                    "2" : " [2] Fahrenheit -> Celsius\n",}

        def conver(opt):
            match opt:
                case "1":
                    return C_to_F()
                case "2":
                    return F_to_C()
                case "c":
                    return convstr()
                case _:
                    print("\n [!] Invalid option")
        while True: 
            print("\n   ---Temprature---")           
            for option in tempopts.values():
                print(option)
            print(" [ enter 'c' to close the conversion unit ]")
            conver(input(" [#] Enter conversion option: "))

    def timeopt():
        timeopts = {"1" : "\n [1] Seconds -> Minutes",
                    "2" : " [2] Seconds -> Hours",
                    "3" : " [3] Minutes -> Seconds",
                    "4" : " [4] Minutes -> Hours",
                    "5" : " [5] Hours -> Seconds",
                    "6" : " [6] Hours -> Minutes\n"}

        def conver(opt):
            match opt:
                case "1":
                    return sec_to_min()
                case "2":
                    return sec_to_hrs()
                case "3":
                    return min_to_sec()
                case "4":
                    return min_to_hrs()
                case "5":
                    return hrs_to_sec()
                case "6":
                    return hrs_to_min()
                case "c":
                    return convstr()
                case _:
                    print("\n [!] Invalid option")
        while True:    
            print("\n   ---Time---")        
            for option in timeopts.values():
                print(option)
            print(" [ enter 'c' to close the conversion unit ]")
            conver(input(" [#] Enter conversion option: "))


    def open(ask): 
        match ask:
            case "1":
                return lenopt()
            case "2":
                return weiopt()
            case "3":
                return volopt()
            case "4":
                return tempopt()
            case "5":
                return timeopt()
            case "c":
                return win_application() # exit --> winapplication
            case _:
                print("\n [!] Invalid option")     

    # fomulas function.............................

    # len / dis

    def inc_to_cm(): 
        try: 
            value = float(input(" [#] Enter the value of inch: "))
            inchtocm = value * 2.54
            print(f"\n [#] Conversion: {value} inch -> {inchtocm:.2f} cm.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def cm_to_inch():
        try:  
            value = float(input(" [#] Enter the value of cm: "))
            cmtoinch = value / 2.54
            print(f"\n [#] Conversion: {value} cm. -> {cmtoinch:.2f} inch")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def ft_to_m():
        try:  
            value = float(input(" [#] Enter the value of ft: "))
            fttom = value * 0.3048
            print(f"\n [#] Conversion: {value} ft. -> {fttom:.2f} m.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")
        
    def m_to_ft():
        try: 
            value = float(input(" [#] Enter the value of m: "))
            mtoft = value / 0.3048
            print(f"\n [#] Conversion: {value} m. -> {mtoft:.2f} ft.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def ml_to_km():
        try:
            value = float(input(" [#] Enter the value of ml: "))
            mltokm = value * 1.609344
            print(f"\n [#] Conversion: {value} ml. -> {mltokm:.2f} km.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def km_to_ml():
        try:
            value = float(input(" [#] Enter the value of km: "))
            kmtoml = value / 1.609344
            print(f"\n [#] Conversion: {value} km. -> {kmtoml:.2f} ml.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    # weight / mass

    def lbs_to_kg():
        try: 
            value = float(input(" [#] Enter your value of lbs: "))
            lbstokg = value * 0.45359237
            print(f"\n [#] Conversion: {value} lbs -> {lbstokg:.2f} kg")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def kg_to_lbs():
        try: 
            value = float(input(" [#] Enter your value of kg: "))
            kgtolbs = value / 0.45359237
            print(f"\n [#] Conversion: {value} kg -> {kgtolbs:.2f} lbs")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def oun_to_gm():
        try: 
            value = float(input(" [#] Enter your value of ounce: "))
            ountogm = value * 28.349523125
            print(f"\n [#] Conversion: {value} ounce -> {ountogm:.2f} gm")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def gm_to_oun():
        try:
            value = float(input(" [#] Enter your value of gm: "))
            gmtooun = value * 28.349523125
            print(f"\n [#] Conversion: {value} gm -> {gmtooun:.2f} ounce")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    # volume (liter)

    def l_to_gl():
        try: 
            value = float(input(" [#] Enter the value of l: "))
            ltogl = value * 0.264172052
            print(f"\n [#] Conversion: {value} l. -> {ltogl:.2f} gl.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def gl_to_l():
        try:
            value = float(input(" [#] Enter the value of gl: "))
            gltol = value / 0.264172052
            print(f"\n [#] Conversion: {value} gl. -> {gltol:.2f} l.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    # temprature 

    def C_to_F():
        try:
            value = float(input(" [#] Enter the value of C: "))
            CtoF = (value * (9/5)) + 32
            print(f"\n [#] Coversion: {value} C -> {CtoF:.2f} F")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def F_to_C():
        try:
            value = float(input(" [#] Enter the value of F: "))
            FtoC = (value - 32) * 5/9
            print(f"\n [#] Coversion: {value} F -> {FtoC:.2f} C")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    # time 

    def sec_to_min():
        try:
            value = float(input(" [#] Enter the value of sec: "))
            sectomin = value / 60
            print(f"\n [#] Conversion: {value} sec. -> {sectomin:.2f} min.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def sec_to_hrs():
        try: 
            value = float(input(" [#] Enter the value of sec: "))
            sectohrs = value / 3600
            print(f"\n [#] Conversion: {value} sec. -> {sectohrs:.2f} hrs.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def min_to_sec():
        try:
            value = float(input(" [#] Enter the value of min: "))
            mintosec = value * 60
            print(f"\n [#] Conversion: {value} min. -> {mintosec:.2f} sec.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def min_to_hrs():
        try:
            value = float(input(" [#] Enter the value of min: "))
            mintohrs = value / 60
            print(f"\n [#] Conversion: {value} min. -> {mintohrs:.2f} hrs.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def hrs_to_sec():
        try: 
            value = float(input(" [#] Enter the value of hrs: "))
            hrstosec = value * 3600
            print(f"\n [#] Conversion: {value} hrs. -> {hrstosec:.2f} sec.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")

    def hrs_to_min():
        try:
            value = float(input(" [#] Enter the value of hrs: "))
            hrstomin = value * 60
            print(f"\n [#] Conversion: {value} hrs. -> {hrstomin:.2f} min.")
            print("------------------------------------------------------")
        except Exception:
            print("\n [!] Invalid value.")


    # starting

    def convstr():
        while True:
            print("\n   ---Conversion Unit---")
            for option in options.values():
                print(option)

            open(input("\n [#] Enter your conversion choice: "))

    # options.............................


    options = {"1" : "\n [1] Length/Distance",
            "2" : " [2] Weight/Mass",
            "3" : " [3] Volume (liquid)",
            "4" : " [4] Temprature",
            "5" : " [5] Time"}


    # Code

    print("+x" * 30)
    print(" [app] Conversion Calulator")
    print("+x" * 30, "\n")
    print(" [#] Press 'c' to close the application.\n")
    print("+x" * 30)

    convstr()



 # gamefunctions
  # NumGuess [RPG]

# gamefuntions

    #NumGuess Rpg

def numguess_rpg():
    def logo():
            print(r"""
                                                       ___________                 
             ______      __    __    ______   _____   |   ________|     __    __    __________      ________   ________        
            |   __  \   |  |  |  |  |   __ \/ __   |  |   |            |  |  |  |  /   _____  \    /  ____ /  /  ____ /          
            |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |   ______   |  |  |  |  |  |_____|  |  /  /___    /  /___ 
            |  |  |  |  |  |  |  |  |  |  |  |  |  |  |   |  |___   |  |  |  |  |  |    ______/   \____  \   \____  \            
            |  |  |  |  |  |__|  |  |  |  |  |  |  |  |   |_____|   |  |  |__|  |  |   |_______   ____/  /   ____/  /   
            |__|  |__|  |________|  |__|  |__|  |__|  |_____________|  |________|  \__________/  /______/   /______/ [RPG]  
                                                                    
            """) 

    def logo_banner():
            print("-|>>>>  " * 18)
            logo()
            print("<<<<|-  " * 18, "\n")

    def game_command():
        return input("\n -|>>>> ")

    def hero_choice():
        clrter()
        global hero_name, hero_weapon, hero_hp, hero_dmg, hero_stats

        hero_hp = 0
        hero_dmg = 0
        
        heroes = {"1" : " [1] Knight\n",
                "2" : " [2] Wizard\n",
                "3" : " [3] Samurai",
                "c" : "\n [c] exit "}
        
        logo_banner()

        print(" --- Choose a hero ---\n")
        for hero_opts in heroes.values():
            print(hero_opts)

        print("\n Warining: Choose a hero wisely. After choosing a hero you can't change it. ")

        while True:
            command = game_command()

            if command not in heroes.keys():
                print(f"\n [!] {command} is an Invalid choice! Try again.")

            if command == "1":
                hero_name = "Knight"
                hero_weapon = "Sword"
                hero_hp += 100
                hero_dmg += 10 
                hero_stats = "Defense and Speed"
                break  
            elif command == "2":
                hero_name = "Wizard"
                hero_weapon = "Stuff Wand"
                hero_hp += 80
                hero_dmg += 15
                hero_stats = "Defense and Accuracy"
                break
            elif command == "3":
                hero_name = "Samurai"
                hero_weapon = "Katana"
                hero_hp += 75
                hero_dmg += 25
                hero_stats = "Speed and Accuracy"
                break
            elif command == "c":
                exit()

    def speed():
        global enemy_name, enemy_hp, enemy_dmg, enemy_high_guess, hero_name, hero_hp, hero_dmg, hero_stats
        
        low = 1

        enemy_guess = random.randint(low, enemy_high_guess)

        print("\n [STAT] Speed Activated")

        print(f"\n |> {enemy_name} = [?] [Hp: {enemy_hp}]")

        player_guess = input(f"\n [ATK] Enter a number between [{low} - {enemy_high_guess}] to attack the {enemy_name}\n\n -|>>>> ")

        try:
            player_guess = int(player_guess)

            if player_guess == enemy_guess:
                enemy_hp -= hero_dmg
                if enemy_hp <= 0:
                    print(f"\n [RES] {hero_name} = {player_guess} - {enemy_guess} = {enemy_name}. " + "-" * 60 + f"[Your ATK Guessed: {player_guess}]")
                    print(f"\n [RES] You killed the {enemy_name}.") 
                    print(f"\n [RES] {enemy_name} HP: 0.")
                    print(f"\n [RES] Victory yours.")
                    print("\n"+"- " * 60)
                    print("\n |> Closing the game. . . .")
                    time.sleep(1)
                    show_levels()
                    
                else:
                    print(f"\n [RES] {hero_name} = {player_guess} - {enemy_guess} = {enemy_name}. " + "-" * 60 + f"[Your ATK Guessed: {player_guess}]")
                    print(f"\n [RES] You attacked the {enemy_name}.") 
                    print(f"\n [RES] {enemy_name} HP: {enemy_hp}")
                    print("\n"+"- " * 60)

            elif player_guess != enemy_guess or low > player_guess or player_guess > enemy_high_guess:
                print(f"\n [RES] You missed your turn to attack." + "-" * 60 + f"[Your ATK Guessed: {player_guess}]")
                print(f"\n [RES] {enemy_name} HP: {enemy_hp}.")
                print("\n"+"- " * 60)
                
        except Exception:
            if player_guess == "c":
                pass
            else:
                print(f"\n [ ! ] '{player_guess}' is an Invalid Attack.")
                print(f"\n [RES] {enemy_name} HP: {enemy_hp}.")
                print("\n"+"- " * 60)

        if player_guess == "c":
            print("\n |> Closing the game. . . .")
            time.sleep(1)
            show_levels()

    def accuracy():
            global enemy_guess, enemy_name
            low_acc = random.randint(1, 2)
            high_acc = random.randint(1, 2)

            low_acc_logic = enemy_guess - low_acc
            high_acc_logic = enemy_guess + high_acc

            print("\n [STAT] Accuracy activated")

            print(f"\n [ACC] {enemy_name} accuracy is [{low_acc_logic} - {high_acc_logic}].")
            
    ## def defense() [Hollow code]

    def knight_stat():
        
        stats = {"1" : "\n [1] Defense",
                "2" : " [2] Speed"}
        print("\n [---Choose a power---]")
        for stat in stats.values():
            print(stat)

        print("\n [Enter any 'key' if you don't need any power]")
        confirm_stat = input("\n -|>>>> ")

        if confirm_stat == "1":
            print("\n [STAT] Defense Activated")
            return "1"
        elif confirm_stat == "2":
            return speed()
        elif confirm_stat == "c":
            print("\n |> Closing the game. . . .")
            time.sleep(1)
            show_levels()

        return confirm_stat

    def wizard_stat():

        stats = {"1" : "\n [1] Defense",
                "3" : " [3] Accuracy"}
        print("\n [---Choose a power---]")
        for stat in stats.values():
            print(stat)

        print("\n [Enter any 'key' if you don't need any power]")
        confirm_stat = input("\n -|>>>> ")

        if confirm_stat == "1":
            print("\n [STAT] Defense Activated")
            return "1"
        elif confirm_stat == "3":
            return accuracy()
        elif confirm_stat == "c":
            print("\n |> Closing the game. . . .")
            time.sleep(1)
            show_levels()

        return confirm_stat

    def samurai_stat():
        stats = {"2" : "\n [2] Speed",
                "3" : " [3] Accuracy" }
        print("\n [---Choose a power---]")
        for stat in stats.values():
            print(stat)

        print("\n [Enter any 'key' if you don't need any power]")
        confirm_stat = input("\n -|>>>> ")

        if confirm_stat == "2":
            return speed()
        elif confirm_stat == "3":
            return accuracy()
        elif confirm_stat == "c":
            print("\n |> Closing the game. . . .")
            time.sleep(1)
            show_levels()

        return confirm_stat

    def character_stats():
        clrter()
        logo_banner()

        print(" --- Hero's Status ---\n")
        print(f"  Hero    : {hero_name}")
        print(f"  Weapon  : {hero_weapon}")
        print(f"  Hp      : {hero_hp}")
        print(f"  Dmg     : {hero_dmg}")
        print(f"  Stats   : {hero_stats}")

        print("\n  [Enter 'c' to close the Hero's Status]")

        while True:
            command = game_command()

            if command == "c":
                show_starting()
            else:
                print(f"\n [!] '{command}' is an Invalid Choice! Try again")
                continue

    def show_levels():
        clrter()
        logo_banner()
        global enemy_name, enemy_hp, enemy_dmg, enemy_high_guess, hdgr
        
        enemy_types = random.choice(["Ghoul", "Wild Beast", "Djinn", "Executioner", "Soul Eater"])
        enemy_hp = 0
        enemy_dmg = 0

        levels_opts = {"1" : " [1] Tutorial",
                        "2" : " [2] Easy",
                        "3" : " [3] Medium",
                        "4" : " [4] Hard",
                        "5" : " [5] Final",
                        "c" : "\n [c] close"} 
        print(" --- Choose a level ---\n")
        for levels_choice in levels_opts.values():
            print(levels_choice)

        while True:
            command = input("\n PLAY LEVEL: ")
            print("\n Loading . . . . .")
            time.sleep(1)

            if command not in levels_opts.keys():
                print(f"\n [!] '{command}' is an Invalid Options!")
            
            elif command == "1":
                enemy_name = f"{enemy_types}"
                enemy_hp += 30
                enemy_dmg += random.randint(6, 10)
                enemy_high_guess = 2
                # Hero Defense Guess Range (hdgr)
                hdgr = 5
                game_logic()
                break
            elif command == "2":
                enemy_name = f"{enemy_types}"
                enemy_hp += 50
                enemy_dmg += random.randint(6, 15)
                enemy_high_guess = 10
                # Hero Defense Guess Range (hdgr)
                hdgr = 20
                game_logic()
                break
            elif command == "3":
                enemy_name = f"{enemy_types}"
                enemy_hp += 75
                enemy_dmg += random.randint(6, 20)
                enemy_high_guess = 15
                # Hero Defense Guess Range (hdgr)
                hdgr = 15
                game_logic()
                break
            elif command == "4":
                enemy_name = f"{enemy_types}"
                enemy_hp += 100
                enemy_dmg += random.randint(6, 25)
                enemy_high_guess = 20
                # Hero Defense Guess Range (hdgr)
                hdgr = 10
                game_logic()
                break
            elif command == "5":
                enemy_name = "The Dark King"
                enemy_hp += 200
                enemy_dmg += random.randint(10, 30)
                enemy_high_guess = 25
                # Hero Defense Guess Range (hdgr)
                hdgr = 5
                game_logic()
                break
            elif command == "c":
                show_starting()

    def show_starting():
        clrter()
        logo_banner()
        
        starting_opts = {"1" : " [1] Levels",
                        "2" : " [2] Hero's stats",
                        "c" : "\n [c] Exit"}
        
        for choice_starting in starting_opts.values():
            print(choice_starting)

        while True:
            command = game_command()
            
            if command not in starting_opts.keys():
                print(f"\n [!] '{command}' is an Invalid Options!")

            if command == "1":
                show_levels()
                game_logic()
            elif command == "2":
                character_stats()
            elif command == "c":
                print(" closing: NumGuess [RPG]. . . .\n")
                time.sleep(1)
                win_application()

    def game_logic():
        
        clrter()
        logo_banner()
        global enemy_name, enemy_hp, enemy_dmg, enemy_guess, enemy_high_guess, hero_name, hero_hp, hero_dmg, hero_stats
        low = 1
        print(f"\n |> You encountered a {enemy_name}.\n")

        while True:
            enemy_guess = random.randint(low, enemy_high_guess)

            print(f"\n [TURN] HERO")

            print(f"\n |> {enemy_name} = [?] [Hp: {enemy_hp}]")

            if hero_name == "Knight":
                hero_stat = knight_stat()
            elif hero_name == "Wizard":
                hero_stat = wizard_stat()
            elif hero_name == "Samurai":
                hero_stat = samurai_stat()

            player_guess = input(f"\n [ATK] Enter a number between [{low} - {enemy_high_guess}] to attack the {enemy_name}\n\n -|>>>> ")

            try:
                player_guess = int(player_guess)

                if player_guess == enemy_guess:
                    enemy_hp -= hero_dmg
                    if enemy_hp <= 0:
                        print(f"\n [RES] {hero_name} = {player_guess} - {enemy_guess} = {enemy_name}. " + "-" * 60 + f"[Your ATK Guessed: {player_guess}]")
                        print(f"\n [RES] You killed the {enemy_name}.") 
                        print(f"\n [RES] {enemy_name} HP: 0.")
                        print(f"\n [RES] Victory yours.")
                        print("\n"+"- " * 60)
                        print("\n |> Closing the game. . . .")
                        time.sleep(1)
                        show_levels()
                        continue
                    else:
                        print(f"\n [RES] {hero_name} = {player_guess} - {enemy_guess} = {enemy_name}. " + "-" * 60 + f"[Your ATK Guessed: {player_guess}]")
                        print(f"\n [RES] You attacked the {enemy_name}.") 
                        print(f"\n [RES] {enemy_name} HP: {enemy_hp}")
                        print("\n"+"- " * 60)

                elif player_guess != enemy_guess or low > player_guess or player_guess > enemy_high_guess:
                    print(f"\n [RES] You missed your turn to attack." + "-" * 60 + f"[Your ATK Guessed: {player_guess}]")
                    print(f"\n [RES] {enemy_name} HP: {enemy_hp}.")
                    print("\n"+"- " * 60)
                    
            except Exception:
                if player_guess == "c":
                    pass
                else:
                    print(f"\n [ ! ] '{player_guess}' is an Invalid Attack.")
                    print(f"\n [RES] {enemy_name} HP: {enemy_hp}.")
                    print("\n"+"- " * 60)

            if player_guess == "c":
                print("\n |> Closing the game. . . .")
                time.sleep(1)
                show_levels()
                continue

            enemy_atk = random.randint(low, hdgr)

            print(f"\n [TURN] ENEMY")

            print(f"\n |> {hero_name} HP: {hero_hp}")

            if hero_name == "Knight":
                hero_stat = knight_stat()
            elif hero_name == "Wizard":
                hero_stat = wizard_stat()
            elif hero_name == "Samurai":
                hero_stat = samurai_stat()

            player_defn_guess = input(f"\n [DEF] Enter a number between [{low} - {hdgr}] to defense.\n\n -|>>>> ")

            try:
                player_defn_guess = int(player_defn_guess)

                if low > player_defn_guess or player_defn_guess > hdgr:
                    if hero_stat == "1": 
                        hero_hp -= 0
                        print(f"\n [DEFn] {hero_name} blocked {enemy_name}'s attack")
                        print(f"\n [RES] {hero_name} HP: {hero_hp}")
                        print("\n"+"- " * 60)
                    else:  
                        hero_hp -= enemy_dmg
                        if hero_hp <= 0:
                            print(f"\n [ ! ] '{player_defn_guess}' is an Invalid Defense.")
                            print(f"\n [RES] You got hit by the {enemy_name}.")
                            print(f"\n [RES] {hero_name} HP: 0")
                            print(f"\n [RES] You Die!")
                            print("\n"+"- " * 60)
                            print("\n |> Closing the game. . . .")
                            time.sleep(1)
                            show_levels()
                            continue

                        else:
                            print(f"\n [ ! ] '{player_defn_guess}' is an Invalid Defense.")
                            print(f"\n [RES] You got hit by the {enemy_name}.")
                            print(f"\n [RES] {hero_name} HP: {hero_hp}")
                            print("\n"+"- " * 60)
                            continue

                if player_defn_guess == enemy_atk:
                    if hero_stat == "1":
                        hero_hp -= 0
                        print(f"\n [DEFn] {hero_name} blocked {enemy_name}'s attack")
                        print(f"\n [RES] {hero_name} HP: {hero_hp}")
                        print("\n"+"- " * 60)
                    else:
                        hero_hp -= enemy_dmg
                        if hero_hp <= 0:
                            print(f"\n [RES] {hero_name} = {player_defn_guess} - {enemy_atk} = {enemy_name}. " + "-" * 60 + f"[Your DEF Guessed: {player_defn_guess}]")
                            print(f"\n [RES] You got hit by the {enemy_name}.")
                            print(f"\n [RES] {hero_name} HP: 0")
                            print(f"\n [RES] You Die!")
                            print("\n"+"- " * 60)
                            print("\n |> Closing the game. . . .")
                            time.sleep(1)
                            show_levels()
                            continue
                        else:
                            print(f"\n [RES] {hero_name} = {player_defn_guess} - {enemy_atk} = {enemy_name}. " + "-" * 60 + f"[Your DEF Guessed: {player_defn_guess}]")
                            print(f"\n [RES] You got hit by the {enemy_name}.") 
                            print(f"\n [RES] {hero_name} HP: {hero_hp}")
                            print("\n"+"- " * 60)

                elif player_defn_guess != enemy_atk:
                    print(f"\n [RES] {hero_name} = {player_defn_guess} - {enemy_atk} = {enemy_name}. " + "-" * 60 + f"[Your DEF Guessed: {player_defn_guess}]")
                    print(f"\n [RES] {enemy_name} missed to attack. ")
                    print(f"\n [RES] {hero_name} HP: {hero_hp}")
                    print("\n"+"- " * 60)

            except Exception:
                if player_defn_guess == "c":
                    pass
                else:
                    hero_hp -= enemy_dmg
                    if hero_hp <= 0:
                        print(f"\n [ ! ] '{player_defn_guess}' is an Invalid Defense.")
                        print(f"\n [RES] You got hit by the {enemy_name}.")
                        print(f"\n [RES] {hero_name} HP: 0")
                        print(f"\n [RES] You Die!")
                        print("\n"+"- " * 60)
                        print("\n |> Closing the game. . . .")
                        time.sleep(1)
                        show_levels()
                        continue

                    else:
                        print(f"\n [ ! ] '{player_defn_guess}' is an Invalid Defense.")
                        print(f"\n [RES] You got hit by the {enemy_name}.")
                        print(f"\n [RES] {hero_name} HP: {hero_hp}")
                        print("\n"+"- " * 60)
                        continue
            
            if player_defn_guess == "c":
                print("\n |> Closing the game. . . .")
                time.sleep(1)
                show_levels()
                continue
    
    def help_game():
        clrter()
        logo_banner()
        print("""
==============================
       HOW TO PLAY
==============================

- The game is a number-guessing RPG.
- Choose your hero and fight enemies in each level.
- Each turn has TWO phases:
   1. Attack → Guess the enemy’s number to deal damage.
   2. Defense → Guess to block the enemy’s strike.

- Win by reducing the enemy’s HP to 0.
- Lose if your HP reaches 0.
- Press 'c' anytime to close or return to menus.

==============================
       HEROES
==============================

Warning: While choosing choose wisely, after that you can't choose anymore.              

[Knight]
- HP: 100 | DMG: 10
- Weapon: Sword
- Powers: Defense, Accuracy
- A strong and balanced fighter.

[Wizard]
- HP: 80 | DMG: 15
- Weapon: Long Wand
- Powers: Defense, Speed
- A magical fighter with agility.

[Samurai]
- HP: 75 | DMG: 25
- Weapon: Katana
- Powers: Speed, Accuracy
- Fast, deadly, but with lower HP.

==============================
       POWERS
==============================
- Defense  : Block incoming attacks.
- Accuracy : Reveal enemy’s hidden range.
- Speed    : Gain an extra attack chance.

==============================
       LEVELS
==============================
- 4 levels total (Easy -> Final Boss).
- Enemies grow stronger with each level.
- Level 5: Dark King awaits as the Final Boss.
==============================
        """)
        input("\n [Press Enter to go back]")
        clrter()
        logo_banner()
                
    start = {"1" : " [1] Start",
            "2" : " [2] Help",
            "c" : "\n [c] Close"}
    print(" starting: NumGuess [RPG]. . . .\n")
    time.sleep(2)
    clrter()
    logo_banner()
    for starting in start.values():
        print(starting)

    while True:
        command = game_command()

        if command not in start.keys():
            print(f"\n  '{command}' is an [!] Invalid options!")
            continue

        if command == "1":
            hero_choice()
            show_starting()
        elif command == "2":
            help_game()
            hero_choice()
            show_starting()
        elif command == "c":
            print(" closing: NumGuess [RPG]. . . .\n")
            time.sleep(1)
            win_application()

#tools function

    # Password Strength Checker

def passwordStrengthner():

    def length_check(enter):
        global result1
        if len(enter) >= 16:
            result1 = "Strong"
        elif len(enter) >= 12 or len(enter) > 8:
            result1 = "Moderate"
        elif len(enter) <= 8:
            result1 = "Weak"
        else:
            result1 = "Too Weak"
        
        return result1
        
    def isaldi(enter):
        global result2

        if any(ch in string.ascii_letters for ch in enter) and any(ch in string.digits for ch in enter):
            result2 = "Yes"
        else:
            result2 = "No"

        return result2

    def letter_check(enter):
        global result3

        if any(ch in string.ascii_uppercase for ch in enter) and any(ch in string.ascii_lowercase for ch in enter):
            result3 = "Yes"
        else:
            result3 = "No"

        return result3

    def spec_char_check(enter):

        global result4

        if any(char in string.punctuation for char in enter):
            result4 = "Yes"
        else:
            result4 = "No"

        return result4


    while True:
        print("." * 60)
        enter_passwd = input("\n[?] Enter your password [type 'ext' to quit]: ")

        if enter_passwd == "ext":
            clrter()
            winbar()
            print("\nExiting: Password Strength Checker. . .")
            time.sleep(1)
            tools_opts()

        length_check(enter_passwd)
        letter_check(enter_passwd)
        isaldi(enter_passwd)
        spec_char_check(enter_passwd)

        print(f"\n[#] Your password: {enter_passwd}")

        print("-" * 50)

        print("[#] Result: \n")
        time.sleep(1)

        print(f"[1] Password Length: {result1}")
        print(f"[2] Letter & Num: {result2}")
        print(f"[3] UPPER & lower: {result3}")
        print(f"[4] Special Char: {result4}")

        print("\n[#] Recommendation: \n")

        if result1 == "Weak" or result1 == "Too Weak":
            print("[!] Use more characters.")

        if result2 == "No":
            print("[!] Use letters and numbers.")

        if result3 == "No":
            print("[!] Use UPPERcase and lowercase letters.")

        if result4 == "No":
            print("[!] Use special character [!,@,#,$,%,....].")

        if result1 == "Moderate" and result2 == "Yes" and result3 == "Yes" and result4 == "Yes":
            print("\n[#] Note: You can use it 100%. But, most of their websites/apps have")
            print("          thier own policies. Create password with their policies.\n\n")
        
        if result1 == "Strong" and result2 == "Yes" and result3 == "Yes" and result4 == "Yes":
            print("\n[#] Note: You can use it 100%. But, most of their websites/apps have")
            print("          thier own policies. Create password with their policies.\n\n")

        if result1 == "Weak" and result2 == "No" and result3 == "No" and result4 == "No":
            print("\n[#] Note: Not recommending this password.\n\n")

        else:
            print("\n[#] Note: Not recommending this password.\n\n")    
#------------------------------------------------------------------------------------------------------------------------------------

# Dictionary

winopts = {"1" : "[1] Applications",
           "2" : "[2] Tools",
           "#" : "\n[#] Power"}
    
apps = {"1" : "[1] Basic Calculator",
        "2" : "[2] Conversion Calculator",
        "3" : "[3] Games",
        "c" : "\n[c] Close",}

tools = {"1" : "[1] Password Strength Checker",
         "c" : "\n[c] Close",}

games = {"1" : "[1] numGuess [RPG]",
         "c" : "\n[c] Close",}

power = {"1" : "[1] Shutdown",
         "c" : "\n[c] Close"}

#------------------------------------------------------------------------------------------------------------------------------------


# Code

# Starting  os

print("starting . . . . .")
time.sleep(3)
l()
l()
starting()
print(" * Note: 'mini os' is a low level operating system simulation created by 'Mohammad Addor'.")
time.sleep(7)
clrter()

# login data

user = "mini"
pswd = "mini"

guess = 3
data = (user, pswd)

# login window page

winbar()
while True:
    l()
    user = input(" [+] Enter username: ") 
    pswd = input(" [+] Enter password: ")
    print("\n" * 2)
    if user == data[0] and pswd == data[1]:
        print(" [+] Login successful.")

        window()

    guess -= 1

    if guess == 0:
        clrter()
        winbar()
        while True: 
            l()
            confirm = input(" [+] Type 'A1B2C3': ")
        
            if confirm == "A1B2C3":
                clrter()
                confirmation()

            else:
                clrter()
                winbar() 
                print(" [!] Incorrect! Try again.")

    else:
        clrter()
        winbar() 
        print(" [!] Incorrect! Try again.")