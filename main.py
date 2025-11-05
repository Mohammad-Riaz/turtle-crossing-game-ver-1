import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Initializing screen
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

# Initializing objects
player = Player()
scoreboard = Scoreboard()
car_manager = CarManager()

# Listening for inputs and control player
screen.listen()
screen.onkeypress(fun=player.move_up, key="Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    # Create and move cars
    car_manager.create_car()
    car_manager.move_cars()

    # Detect finish line
    if player.is_at_finish_line():
        player.reset_position()
        car_manager.level_up()
        scoreboard.level_up()


    # Detect Collision with cars
    for car in car_manager.all_cars:
        if player.distance(car) < 20:
            scoreboard.game_over()
            game_is_on = False

screen.exitonclick()