# Battle Royale Game Launch(By the way these are parameterless functions where dealing with though the next chapter will cover them)

# yup the documentation for this is gonna be something but atleast we made this ...like the good ol' days(both in royale and coding)
def find_teammates():
    result = max_players - no_of_teammates
    return result

def battle_royale(): 
    global max_players # Declare the type of variable you want to use first and then define it afterwards
    global no_of_teammates  
    max_players = 3 
    while True:
        no_of_teammates = int(input("Enter the number of teammates(max 3 players):"))

        if 0 < no_of_teammates < 3:
             print(f"Finding {find_teammates()} players...\n"
                   f"Match starting...")
             break
        elif no_of_teammates > 3:
            print(f"Error, a squad can only have {max_players} players max.")
        elif no_of_teammates < 0:
            print("Error, invalid squad number stated")
        elif no_of_teammates == 0:
            print("Error,squad has to have atleast one player.")
        else:
            print("Be ready to dive in players! \v Match starting......")
            break

def practice():
    print(f"Launching practice in {desired_map} training grounds....")

print ("Welcome to Gun Gale online...\n")
while True:
     gameplay_option = input("Select Gamemode(Br/practice):").lower()

     if gameplay_option not in ["br", "battle royale", "practice"]:
         print("Invalid Gamemode stated.")
     else:
        if gameplay_option not in ["br", "battle royale", "practice"]:
             print("Invalid option stated")
        elif gameplay_option in ["br", "battle royale"]:
             battle_royale() # ive just remembered that  a function without parenthesis is a storage for its memory location, with some disposition.
        elif gameplay_option == "practice":
              while True:
                desired_map = str(input("Enter map(midnightcity or humernberg):")).lower() 

                if desired_map not in ["midnightcity", "humernberg"]:
                     print("invalid map stated")
                else:
                    practice()
                    break
        break

