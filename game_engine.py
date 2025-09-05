import components
import mp_game_engine
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level= logging.DEBUG, filename='log_output.log')

def attack(coordinates : tuple, board : list, battleships : dict):
    '''
    This function is the random algorithm, where the ships are all placed randomly if possible. It places one ship at a time,
    with a random location and orientation. It tries a set amount of times to place a random ship before it gives up and they
    cannot be placed. Could be optimised as if the earlier ships are placed in a certain way, it will stop the later ships
    from being able to be placed, even if it is possible for every ship to be placed.

    Arguments:
        (tuple) coordinates : the coordinates of the attack location
        (list) ships: the ships to be placed
        (dict) battleships : the dictionary storing the amount of each battleship remaining


    Returns:
        (bool) true or false depending on whether the attack hit
    '''
    #Checking if there is a ship at the selected location
    logger.info("Attack Started")
    logger.debug("Attacked coords:" + str([coordinates[0],coordinates[1]]))
    logger.debug("Attacked item:" + str(board[coordinates[0]][coordinates[1]]))
    if (board[coordinates[1]][coordinates[0]] != None):
        ship_name = board[coordinates[1]][coordinates[0]]
        #Checking if the ship exists in the ship list
        if (ship_name not in battleships):
            logger.error("ship_name does not exist in battleships")
            #raise Exception("Ship name mismatch")
        #Reducing the amount of ship remaining
        battleships[ship_name] -= 1
        logger.debug("Ship:" + str(ship_name) + " has " + str(battleships[ship_name]) + " components left")
        #If none of the ship is remaning, removing the ship entirely from the list
        if (battleships[ship_name] <= 0):
            battleships.pop(ship_name)  
        #Removing the component of the ship from the board
        board[coordinates[1]][coordinates[0]] = None
        logger.info("End of Attack: No Hit")
        return True
    else:   
        logger.info("End of Attack: No Hit")
        return False


def cli_coordinates_input():
    '''
    This function takes in the user input, getting the X coordinate and the y coordinate that they would like to attack.
    It makes sure the coordinates are valid, however it does not check if the coordinates are out of range, as the 
    specification says it takes no arguments.

    Arguments:
        None


    Returns:
        None
    '''
    logger.info("Coordinates input started")
    x_coord = None
    y_coord = None
    #While the x coordinate and the y coordinate aren't valid
    while (x_coord == None or y_coord == None):
        #Getting the user input
        user_input = input("Please enter the coordinates in the format x,y: \n")
        input_tuple = user_input.replace(" ", "").split(",")
        #Checking the user input is in the correct format
        try:
            x_coord = int(input_tuple[0])
            y_coord = int(input_tuple[1])
            #Checking if the coords are out of the board size
            if (x_coord > components.board_size - 1 or y_coord > components.board_size - 1):
                x_coord = None
                y_coord = None
                logger.warning("Invalid Coordinates entered")
                raise Exception
            return [x_coord, y_coord]
        except:
            print("The coordinates are not in the correct format")
    logger.info("Coordinates input ended")
        


def simple_game_loop():
    '''
    This function is the simple game loop. It allows the user to have a 1 player game against a custom placed board.

    Arguments:
        None


    Returns:
        None
    '''
    logger.info("Simple Game Loop Started")
    #Creating the game
    print("Welcome to the battleships game")
    battleships = components.create_battleships()
    #Getting the custom board
    board = components.place_battleships(components.initialise_board(), battleships, "default")
    #Allowing the user to attack until the game is over
    logger.info("Getting User input started")
    while (len(battleships) > 0):
        print("Hit" if attack(cli_coordinates_input(), board, battleships) else "Miss")
    print("Game over")
    logger.info("End of game")


    

#Running the main game
if __name__ == '__main__':
    simple_game_loop()