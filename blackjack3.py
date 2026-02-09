# -----------------------------------------------------------------------------------------------------------------------------------------------
import random
deck = []  # GLOBAL deck
# --------------------------------------------------------------------------------------------------------------------------------------------
def moneyavailability(money):
    if money>=100:
        print(f"AVAILABLE BALANCE : {money}")
        bet=int(input("PLACE YOUR BETS(100/250/500/1000/2500/5000/10000) : "))
        if betcheck(bet,money):
            cardpick(money,bet)
        else:
            print(f"PLEASE TRY ANY OTHER BET OPTION(100/250/500/1000/2500/5000/10000)")
            moneyavailability(money)
    else:
        print(f"NOT ENOUGH MONEY.\nAVAILABLE BALANCE : {money}")
        return money
    
def betcheck(bet,money):
    match bet:
        case 100|250|500|1000|2500|5000|10000:
            if(money>=bet):
                return True
        case _:
            return False

def transactions(money,status,bet):
    if status==1: 
        #win
        money=money+1.5*bet
    elif status==0: 
        # lose
        money=money-1*bet
    else:
        # draw
        money=money
    moneyavailability(money)
# --------------------------------------------------------------------------------------------------------------------------------------------
def draw_card(deck,hand_deck,hand_val):
    card=random.choice(deck)
    hand_deck.append(card)
    hand_val+=card[1]
    deck.remove(card)
    return hand_deck,hand_val

def ace_handling(hand_deck):
    new_val=0
    for card in hand_deck:
        if(card[0].startswith("ACE")):
            if(new_val<11):
                new_val+=card[2]
            else:
                new_val+=card[1]
        else:
            new_val+=card[1]
    return new_val

def outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status):
    print(f"USER CARDS : {user_deck} VALUE : {user_val}")
    print(f"COMP CARDS : {comp_deck} VALUE : {comp_val}")
    transactions(money,status,bet)

def play(money,user_val,comp_val,user_deck,comp_deck,bet):
    print(f"USER CARDS : {user_deck} VALUE : {user_val}")
    print(f"COMP CARDS : {comp_deck} VALUE : {comp_val}")

    status=-1
            
    hos = input("HIT (H) OR STAND (S): ")
    if hos.upper() == "S":
        while comp_val <= 16:
            comp_deck,comp_val = draw_card(deck,comp_deck,comp_val)
            
        if comp_val > 21:
            status=1
            print("COMPUTER BUSTS! YOU WIN! 🎉")
            outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status)
            

        elif comp_val > user_val:
            status=0
            print("COMPUTER WINS! 😞")
            outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status)
            
        elif user_val>comp_val:
            status=1
            print("YOU WIN! 🎉")
            outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status)

        else:
            status=-1
            print("ITS A TIE")
            outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status)

    elif hos.upper()=="H":
        user_deck,user_val = draw_card(deck,user_deck,user_val)
        user_val=ace_handling(user_deck)

        if(user_val==21):
            status=1
            print("YOU WIN! 🎉")
            outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status)

        elif user_val>21:
            status=0
            print("YOU BUST :(")
            outcome(money,user_val,comp_val,user_deck,comp_deck,bet,status)

        else:
            play(money,user_val,comp_val,user_deck,comp_deck,bet)

    
# -----------------------------------------------------------------------------------------------------------------------------------------------
def cardpick(money,bet):
    global deck
    list1 = ["ACE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE", "TEN", "KING", "QUEEN", "JACK"]
    list2 = ["OF HEART", "OF DIAMOND", "OF CLUBS", "OF SPADES"]
    list3=[x+" "+y for x in list1 for y in list2]
    val=1
    deck=[]
    for k in list3:
        if val<=10:
            if k.startswith("ACE"):
                deck.append((k,1,11))
            else:
                deck.append((k,val))
        else:
            deck.append((k,10))
        if k.endswith("SPADES"):
            val=val+1
        
    deck_val=int(input("ENTER THE NUMBER OF DECKS YOU WANT TO PLAY WITH : "))
    deck=deck*deck_val

    random.shuffle(deck)

    user_deck=[]
    user_val=0

    for _ in range(2):
        user_deck,user_val=draw_card(deck,user_deck,user_val)
    
    user_val=ace_handling(user_deck)

    comp_deck=[]
    comp_val=0

    for _ in range(1):
        comp_deck,comp_val=draw_card(deck,comp_deck,comp_val)

    if(user_val==21):
        status=1
        print(f"USER CARDS : {user_deck} VALUE : {user_val}")
        print(f"COMP CARDS : {comp_deck} VALUE : {comp_val}")
        print("YOU WIN! 🎉")
        transactions(money,status,bet)
    
    play(money,user_val,comp_val,user_deck,comp_deck,bet)
# -----------------------------------------------------------------------------------------------------------------------------------------------
money=int(input("ENTER AMOUNT TO DEPOSIT : "))
moneyavailability(money)
# -----------------------------------------------------------------------------------------------------------------------------------------------