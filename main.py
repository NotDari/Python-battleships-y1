from flask import Flask, render_template,jsonify,request,redirect, url_for
import components
import mp_game_engine
import game_engine
import json
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level= logging.DEBUG, filename='log_output.log')

app = Flask(__name__)



#These are the variables that are stored between stages. For example between the placement endpoint 
#and the main game or (/), the player_board has to be saved. 

player1_board = None
player2_board = None
player1_ships = None
player2_ships = None
setup_completed = False;placement_completed = False
board_size = 10
difficulty = "Easy"


@app.route('/', methods =['GET'])
def root():
   '''
   This function is called when the / endpoint is called. If the placement hasn't already been set, then the user is
   redirected to the placement web address. If everything is ready, it returns/ renders the main game template, 
   passing in the player board.

   Arguments:
      None

   Returns:
      (String) The game render template
      || 
      (Response) A redirect to the user 
   '''
   logger.info("Root endpoint called, ready to play:" + str((player1_board == None or placement_completed == False)))
   if (player1_board == None or placement_completed == False):
      return redirect("/placement")
   return render_template("main.html", player_board = player1_board)
 
@app.route('/placement', methods=['GET','POST'])
def placement_interface():
   """
   This function is called when the /placement endpoint is called. If the placement hasn't already been set, then the user is
   redirected to the placement web address. If everything is ready, it returns/ renders the main game template, 
   passing in the player board.

   Arguments:
      None

   Returns:
      (String) The Placement render template
      || 
      (Response) A jsonify message, telling the template that the placement was completed
   """
   logger.info("Placement endpoint called:" + str(request.method))
   #Seeing if it is a GET request or POST
   if (request.method == "GET"):
      #Checking if the /setup endpoint has been previously called. If not, setting up the game
      if (setup_completed == False):
         game_setup()
      #Rendering the plaement template
      return render_template("placement.html", ships = player1_ships, board_size = board_size)
   if (request.method == "POST"):
      #Reading the json data
      data = request.get_json()
      global player1_board, placement_completed
      #Placing the ships into the 1st players board using the placement data provided
      # and adding player1 to the players dictionary, so the ships can be reduced
      player1_board = components.custom_algorithm(player1_board, player1_ships, data)
      mp_game_engine.players["player1"] = [player1_ships,player1_board]
      #Marking the placement as completed and signalling a success to the template
      placement_completed = True
      logger.info("Placement Successful")
      return jsonify({"message" : "success"})

@app.route('/attack', methods =['GET'])
def process_attack():
   """
   This function is called during the main game by the main.html template when an attack is performed. This
   function checks whether the players attack was a hit, generates an AI attack and check if anybody has won and if 
   game is over.

   Arguments:
      None

   Returns:
   (Response) A jsonify message, telling the template that the placement was completed
   || 
   (Response) A jsonify message, telling the template that the atta
   ||
   (Response) A jsonify message, telling the template that the placement was completed
   """
   logger.info("Attack endpoint called")
   #Getting the request args if they exist
   if request.args:
      x = request.args.get('x')
      y = request.args.get('y')
      logger.debug("Attack Coords:" + str([x,y]))
   players = mp_game_engine.players
   #Performing player1's attack, checking if it was a hit.
   hit = game_engine.attack((int(x),int(y)), players["player2"][1], players["player2"][0])
   logger.info("Players attack:" + str(hit))
   #Checking if player2 has any ships remaining. If not, tells the template the game is over and player1 won.
   if (len(players["player2"][0]) == 0):
      logger.info("Player 1 won the game")
      return jsonify({'hit': hit, "finished" : "Player 1 won!"})
   #Generating ai's attack
   ai_coords = mp_game_engine.generate_difficulty_attack(players["player1"][1], difficulty= difficulty)
   logger.debug("Ai attack:" + str(ai_coords))
   #Performing player2's attack, checking if it was a hit.
   ai_hit = game_engine.attack(ai_coords, players["player1"][1], players["player1"][0])
   logger.info("AI attack:" + str(ai_hit))
   #Checking if player1 has any ships remaining. If not, tells the template the game is over and player2 won.
   if (len(players["player1"][0]) == 0):
      logger.info("AI won the game")
      return jsonify({'hit': hit,'AI_Turn': (x,y), "finished" : "The ai won!"})
   #If nobodys won, tells the template if player1's attack hit, and where the AI attacked. 
   return jsonify({'hit': hit,'AI_Turn': ai_coords})


@app.route('/setup', methods =['GET', 'POST'])
def setup():
   """
   This function is called when the /setup endpoint is called. If its a GET request it returns the SetUpMenu.html 
   template, if its a POST request, it saves the data provided by the template. 

   Arguments:
      None

   Returns:
      (String) The SetUpMenu render template
      || 
      (Response) A jsonify message, telling the template that the setup was completed
   """
   logger.info("Setup endpoint called" + str(request.method))
   #Checking if the request is a GET or POSt
   if (request.method == "GET"):
      #Returning the SetUp template
      return render_template("SetUpMenu.html")
   if (request.method == "POST"):
      #Getting the json data and setting up the params based on the data
      global board_size, difficulty
      data = request.get_json()
      board_size = int(data['boardSize'])
      difficulty = data['difficulty']
      logger.debug("Chosen difficulty:" + str(difficulty) + " and chosen board_size:"+ str(board_size))
      #Setting up the game and telling the setup that it was a success
      game_setup()
      return jsonify({"message" : "success"})


def game_setup():
   '''
   This function is called to setup the game. It creates the ships and boards for both players aswell as initiliasing
   the players dict. It then places the AI's ships onto the board.

   Arguments:
      None

   Returns:
      None
   '''
   logger.info("Game setup")
   global player1_ships, player2_ships, player1_board, player2_board
   #Creating the player ships based on battleships.txt
   player1_ships = components.create_battleships()
   player2_ships = components.create_battleships()
   #Creating the players' boards. 
   player1_board = components.initialise_board(board_size)
   player2_board = components.initialise_board(board_size)
   #Creating the players dict
   players = mp_game_engine.players
   
   #Placing player2's battleships
   players["player2"] = [player2_ships,components.place_battleships(player2_board, player2_ships, "random")]
   

# Running the 
if __name__ == '__main__':
   app.run()



    