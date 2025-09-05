## Introduction

This is my year 1 Computer Science Introduction to programming project where I received a grade of 96%.

All the features before the more advanced features are complete. This includes flask, pytesting, and logging.
In the advanced features only the ai difficulty part was complete. In addition, a custom endpoint to alter the
board size or the ai difficulty was created.

## Installation
This project includes a virtual environment containing the required packages so that should be activated. In order
to run the ai_opponent_game_loop, run the mp_game_engine.py file and access it via the terminal. When testing the graphical interface, make sure to use a browser that has javascript enabled. The code works in python 3.11.5 and thus it is recommended to use that version to guarantee it works.

## Usage 

In order to run the simple_game_loop, run the game_engine.py and access it via the terminal. In order to access the graphical user interface, run the main.py project and then acess either the 127.0.0.1:5000/placement endpoint for the game with default configurations or 127.0.0.1:5000/setup in order to be able to customise the difficulty and board size.

## Configuration

There are two configuration files that can be used to alter the game state for the terminal game. These are battleships.txt and placements.json . These must be placed in the root folder of the project and be in the following formats. 

battleships.txt must have one ship on each line with the length of the ship after the colon. Here is an example format:

Aircraft_Carrier:5
Battleship:4
Cruiser:3
Submarine:3
Destroyer:2

placements.json must be in a json literal format with each key being the ship name and the value being an array. The array
must be in the following format [x_coord, y_coord, orientation] with orientation being either h or v. Here is an example:

{
    "Aircraft_Carrier":["0","0","h"],
    "Battleship":["2","2","v"],
    "Cruiser":["4","4","h"],
    "Submarine":["6","6","v"],
    "Destroyer":["8","8","h"]
}

The log_output.log file contains all the log debugging details and so should only be used for development.

## Authors

- [Dariush Tomlinson] - Creator


## License

MIT License

Copyright (c) [2023] [Dariush Tomlinson]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.