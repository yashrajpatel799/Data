import random
snakes={
    99:54,
    70:55,
    52:35,
    25:12,
    95:32,
}

ladder={
    6:62,
    11:40,
    60:75,
    46:71,
    17:86,
    75:83,
    30:80
}
def rollind_dice():
    return random.randint(1,6)
def play_snake_ladder():
    positions =[0,0]
    player =0
    while(True):
        input(f'\nplayer{player +1} press roll the dice')
        dice=rollind_dice()
        print(f"player {player +1}rolled a  {dice}")

        if positions[player ]+ dice <= 100 :
            positions[player ]+= dice
        if positions[player] in snakes:
        
            print("snake bitten")
            positions[player]=snakes[positions[player]]
        elif positions[player]in ladder:
            print("player got the the ladder")
            positions[player]=ladder[positions[player]]    
        if positions[player] ==100:
            print(f"playerr{player +1}")
        break
        player =1-player

if __name__ =="__main__":
    print("welcome to snake and ladder game")
    play_snake_ladder()