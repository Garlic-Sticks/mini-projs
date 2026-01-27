import random
import matplotlib.pyplot as plt
import numpy as np

simulations = int(input('enter no. of simulations: '))
player_choice = np.random.randint(0,3, size=simulations)
bot_choice = np.random.randint(0,3, size=simulations)
decider = (player_choice - bot_choice) % 3
player_win = (decider == 1)
bot_win = (decider == 2)
no_win = (player_choice == bot_choice)
total_player_wins = np.sum(player_win)
total_bot_wins = np.sum(bot_win)
total_no_wins = np.sum(no_win)
print(total_player_wins, total_bot_wins, total_no_wins)
plt.pie([total_player_wins, total_bot_wins, total_no_wins], autopct='%1.2f%%')
plt.show()

