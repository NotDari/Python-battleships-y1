import random
import components
import game_engine
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level= logging.DEBUG, filename='log_output.log')

#Initialising empty players dict
players = {}
#Array to store previous attacks made by the ai
previous_attacks = []

def generate_attack():
    '''
    This function takes in no arguments however it uses the global board_size in components,
    and generates random coordinates for the ai to attack.
    Params:
        None

    Returns:
        (tuple) A tuple containing both the column Number and row Number
    '''
    logger.info("Generate attack called")
    #Since randRange does not include the higher end, it is ok to use the size of the list
    #Generating random column and row number
    if (components.board_size > 1):
        column_number = random.randrange(components.board_size)
        row_number = random.randrange(components.board_size)
    else :
        column_number = 0
        row_number = 0
    logger.debug("Generate attack coordinates:" + str([column_number, row_number]))
    return (column_number, row_number)

def generate_attack_medium(board : list):
    '''
    This function takes in the board, and generates random coordinates for the ai to attack making sure to never attack
    a square that's been attacked previously.
    Params:
        (list) board : the board, so that the attack can be generated within the bounds

    Returns:
        (list) A list containing both the column Number and row Number
    '''
    logger.info("Generate attack medium called")
    boardSize = (len(board))
    #Until coordinates that have never be attacked before are chosen, looping through
    while True:
        column_number = random.randrange(boardSize)
        row_number = random.randrange(boardSize)
        if ([column_number, row_number] not in previous_attacks):
            break
        logger.debug("Generate attack in previous attacks")
    previous_attacks.append([column_number, row_number])
    logger.debug("Generate attack coordinates:" + str([column_number, row_number]))
    return [column_number, row_number]

def generate_difficulty_attack(board : list, difficulty = "Easy"):
    '''
    This function takes in the board and the difficulty and chooses which attack to use based on the difficulty. 

    Params:
        (list) board : the board, so that the attack can be generated within the bounds
        (str) difficulty : the difficulty of the attack to be generated
            --default: Easy

    Returns:
        (list) Calls another function which will always return a list containing both the column Number and row Number.
    '''
    match difficulty:
        case "Easy":
            logger.info("Generate attack Easy difficulty called")
            return generate_attack()
        case "Medium":
            logger.info("Generate attack Medium difficulty called")
            return generate_attack_medium(board)
        case "Difficult":
            logger.info("Generate attack Difficult difficulty called")
            return generate_attack_difficult(board)
        case _:
            logger.info("Generate attack default difficulty called")
            return generate_attack()


next_attacks = []
def generate_attack_difficult(board : list):
    '''
    This function takes in the board, and generates random coordinates for the ai to attack making sure to never attack
    a square that's been attacked previously, and attacking squares around it if a hit occurred.
    Params:
        (list) board : the board, so that the attack can be generated within the bounds

    Returns:
        (list) A list containing both the column Number and row Number of the attack
    '''
    logger.info("Generate attack difficult called")
    board_size = (len(board))
    #Looping until a valid attaack occurs
    while True:
        #If there are no previous hits to check around
        if (len(next_attacks) == 0):
            #Getting the random coords
            y_coord = random.randrange(board_size)
            x_coord = random.randrange(board_size)  
            logger.debug("Generating new attack: " + str([x_coord, y_coord]))
            #If these coordinates haven't been attacked previously
            if ([x_coord, y_coord] not in previous_attacks):
                #If this attack will be a hit
                if (board[y_coord][x_coord] != None):
                    #Adding the 4 coordinates around the attack to a list for future use
                    #It first checks that the coordinates to be added haven't been previously attacked and have not saved
                    #to be attacked
                    if (y_coord + 1 <= board_size - 1):
                        if ([x_coord,y_coord + 1] not in previous_attacks):
                            if ([x_coord, y_coord + 1] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord,y_coord + 1]))
                                next_attacks.append([x_coord,y_coord + 1])
                    if (y_coord - 1 >= 0):
                        if ([x_coord,y_coord - 1] not in previous_attacks):
                            if ([x_coord, y_coord - 1] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord,y_coord - 1]))
                                next_attacks.append([x_coord,y_coord - 1])
                    if (x_coord + 1 <= board_size - 1):
                        if ([x_coord + 1,y_coord] not in previous_attacks):
                            if ([x_coord + 1, y_coord] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord + 1,y_coord]))
                                next_attacks.append([x_coord + 1,y_coord])
                    if (x_coord - 1 >= 0):
                        if ([x_coord - 1,y_coord] not in previous_attacks):
                            if ([x_coord - 1, y_coord] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord - 1,y_coord]))
                                next_attacks.append([x_coord - 1,y_coord])

                    
                break
        else:
            #Getting the coords of the next to be attacked
            x_coord = next_attacks[0][0]
            y_coord = next_attacks[0][1]
            logger.debug("Using previous attack: " + str([x_coord, y_coord]))
            #If this attack will be a hit
            if (board[y_coord][x_coord] != None):
                    #Adding the 4 coordinates around the attack to a list for future use
                    #It first checks that the coordinates to be added haven't been previously attacked and have not saved
                    #to be attacked
                    if (y_coord + 1 <= board_size - 1):
                        if ([x_coord,y_coord + 1] not in previous_attacks):
                            if ([x_coord, y_coord + 1] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord,y_coord + 1]))
                                next_attacks.append([x_coord,y_coord + 1])
                    if (y_coord - 1 >= 0):
                        if ([x_coord,y_coord - 1] not in previous_attacks):
                            if ([x_coord, y_coord - 1] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord,y_coord - 1]))
                                next_attacks.append([x_coord,y_coord - 1])
                    if (x_coord + 1 <= board_size - 1):
                        if ([x_coord + 1,y_coord] not in previous_attacks):
                            if ([x_coord + 1, y_coord] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord + 1,y_coord]))
                                next_attacks.append([x_coord + 1,y_coord])
                    if (x_coord - 1 >= 0):
                        if ([x_coord - 1,y_coord] not in previous_attacks):
                            if ([x_coord - 1, y_coord] not in next_attacks):
                                logger.debug("Preparing next attack: " + str([x_coord - 1,y_coord]))
                                next_attacks.append([x_coord - 1,y_coord])
            #Removing this attack from future attacks
            next_attacks.pop(0)
            break
    #Adding the attack to the attack history
    previous_attacks.append([x_coord, y_coord])
    return [x_coord, y_coord]
       
            
    

def ai_opponent_game_loop():
    '''
    This function is the ai opponent game loop. It allows the user to have a game against the ai, where the first person
    to destroy all of their opponent's battleships wins.

    Arguments:
        None


    Returns:
        None
    '''
    logger.info("Ai game loop started")
    #Starting the game
    print("Welcome to the battleships game")
    player_battleships = components.create_battleships()
    ai_battleships = components.create_battleships()
    global players
    #Putting the players ships in the player dict
    players["player1"] = [player_battleships,components.place_battleships(components.initialise_board(), player_battleships, "custom")]
    players["ai"] = [ai_battleships,components.place_battleships(components.initialise_board(), ai_battleships, "random")]
    #Checking both players still have all their ships
    logger.info("Starting userInput loop")
    while (len(players["player1"][0]) > 0 and len(players["ai"][0]) > 0):
        #Checking if hit or miss
        logger.info("Player attack")
        print("Hit" if game_engine.attack(game_engine.cli_coordinates_input(), players["ai"][1], players["ai"][0]) else "Miss")
        #Checking if the ai still has all their ships
        if (len(players["ai"][0]) > 0):
            #Ai attack
            logger.info("Computer attack")
            print("Computer's atttack: " + ("Hit" if game_engine.attack(game_engine.mp_game_engine.generate_attack(), players["player1"][1], players["player1"][0]) else "Miss"))
            #Showing the board in the ascii format
            logger.info("Printing board")
            print("Here is your current board:")
            board_string = ""
            for row in players["player1"][1]:
                for field in row:
                    board_string += ("-" if field == None else "x")
                board_string += "\n"
            print(board_string)
    #Checking who won the game
    if (len(players["player1"][0]) > 0):
        logger.info("Player won")
        print("You WON !!!!")
    else:
        logger.info("AI won")
        print("The AI WON :(")
    

#Running the main game
if __name__ == '__main__':
    ai_opponent_game_loop()