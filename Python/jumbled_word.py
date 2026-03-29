import random
def choose():
    word=["rainbow","science","computer","programming",'water',"board"]
    pick=random.choice(word) 
    return pick

def jumble(word):
    jumbled=''.join(random.sample(word,len(word)))
    return jumbled

def thanks(p1,p2,pp1,pp2):
    print( p1 ,"scoreis",pp1)
    print( p2 ,"scoreis",pp2)
    print( "thaky")
    print( "have anice day")

def play():
    p1=input("player 1 ,enter your name :")
    p2=input("player 2 ,enter your name :")

    pp1=0
    pp2=0
    turn=0
    while(1):
        picked_word=choose()
        qn=jumble(picked_word)
        print(qn)
        if turn%2==0:
            print(p1,"your turn ")
            ans=input("what is on your answer :")
            if ans==picked_word:
                pp1+=1
                print(p1,"your scoce",pp1)
            else:
                print("better luck next time ")
            
            
        else:
            print(p2,"your turn")
            if turn%2==1:
            #  print(p2,"your turn")
              ans=input("what is on your answer :")
              if ans==picked_word:
                pp2+=1
                print(p2,"your scoce",pp2)
              else:
                print("better luck next time")
            c=int(input("press 1 for continues and press o for end"))     
            if c==0:
                thanks(p1,p2,pp1,pp2)
                break
        turn+=1

play()
