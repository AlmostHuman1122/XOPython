yesno = input("Would you like to play XO? (yes or no)\n")
while yesno == "yes":
    player1 = input("Player 1:\n")
    player2 = input("Player 2:\n")
    win = 0
    box1 = ("1 ")
    box2 = ("2 ")
    box3 = ("3 ")
    box4 = ("4 ")
    box5 = ("5 ")
    box6 = ("6 ")
    box7 = ("7 ")
    box8 = ("8 ")
    box9 = ("9 ")
    XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
    print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
    while win == 0:
        num1 = int(input("Please choose a number:\n"))
        if num1 == 1 and box1 == "1 ":
            box1 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 1 and box1 != "1 ":
            print ("ERROR!")
            exit()
        elif num1 == 2 and box2 == "2 ":
            box2 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 2 and box2 != "2 ":
            print ("ERROR!")
            exit()
        elif num1 == 3 and box3 == "3 ":
            box3 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 3 and box3 != "3 ":
            print ("ERROR!")
            exit()
        elif num1 == 4 and box4 == "4 ":
            box4 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 4 and box4 != "4 ":
            print ("ERROR!")
            exit()
        elif num1 == 5 and box5 == "5 ":
            box5 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 5 and box5 != "5 ":
            print ("ERROR!")
            exit()
        elif num1 == 6 and box6 == "6 ":
            box6 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 6 and box6 != "6 ":
            print ("ERROR!")
            exit()
        elif num1 == 7 and box7 == "7 ":
            box7 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 7 and box7 != "7 ":
            print ("ERROR!")
            exit()
        elif num1 == 8 and box8 == "8 ":
            box8 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 8 and box8 != "8 ":
            print ("ERROR!")
            exit()
        elif num1 == 9 and box9 == "9 ":
            box9 = ("X ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num1 == 9 and box9 != "9 ":
            print ("ERROR!")
            exit()


        XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
        if (box1 == "X " and box2 == "X " and box3 == "X ") or (box1 == "X " and box4 == "X " and box7 == "X ") or (box1 == "X " and box5 == "X " and box9 == "X ") or (box4 == "X " and box5 == "X " and box6 == "X ") or (box7 == "X " and box8 == "X " and box9 == "X ") or (box2 == "X " and box5 == "X " and box8 == "X ") or (box3 == "X " and box6 == "X " and box9 == "X ") or (box3 == "X " and box5 == "X " and box7 == "X "):
            win = 1
            break

        if (box1 == "X " or box1 == "O ") and (box2 == "X " or box2 == "O ") and (box3 == "X " or box3 == "O ") and (box4 == "X " or box4 == "O ") and (box5 == "X " or box5 == "O ") and (box6 == "X " or box6 == "O ") and (box7 == "X " or box7 == "O ") and (box8 == "X " or box8 == "O ") and (box9 == "X " or box9 == "O "):
            win = 3
            break




    
        num2 = int(input("Please choose a number:\n"))
        if num2 == 1 and box1 == "1 ":
            box1 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 1 and box1 != "1 ":
            print ("ERROR!")
            exit()
        elif num2 == 2 and box2 == "2 ":
            box2 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 2 and box2 != "2 ":
            print ("ERROR!")
            exit()
        elif num2 == 3 and box3 == "3 ":
            box3 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 3 and box3 != "3 ":
            print ("ERROR!")
            exit()
        elif num2 == 4 and box4 == "4 ":
            box4 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 4 and box4 != "4 ":
            print ("ERROR!")
            exit()
        elif num2 == 5 and box5 == "5 ":
            box5 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 5 and box5 != "5 ":
            print ("ERROR!")
            exit()
        elif num2 == 6 and box6 == "6 ":
            box6 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 6 and box6 != "6 ":
            print ("ERROR!")
            exit()
        elif num2 == 7 and box7 == "7 ":
            box7 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 7 and box7 != "7 ":
            print ("ERROR!")
            exit()
        elif num2 == 8 and box8 == "8 ":
            box8 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 8 and box8 != "8 ":
            print ("ERROR!")
            exit()
        elif num2 == 9 and box9 == "9 ":
            box9 = ("O ")
            XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
            print ( "\n", XO[0], XO[1], XO[2], "\n", XO[3], XO[4], XO[5], "\n", XO[6], XO[7], XO[8], "\n")
        elif num2 == 9 and box9 != "9 ":
            print ("ERROR!")
            exit()




        XO = [box1, box2, box3, box4, box5, box6, box7, box8, box9]
        if (box1 == "O " and box2 == "O " and box3 == "O ") or (box1 == "O " and box4 == "O " and box7 == "O ") or (box1 == "O " and box5 == "O " and box9 == "O ") or (box4 == "O " and box5 == "O " and box6 == "O ") or (box7 == "O " and box8 == "O " and box9 == "O ") or (box2 == "O " and box5 == "O " and box8 == "O ") or (box3 == "O " and box6 == "O " and box9 == "O ") or (box3 == "O " and box5 == "O " and box7 == "O "):
            if win != 1:
                win = 2
            else:
                win = 1
                break



      
    if win == 1:
        print (player1, "is victorious!")
    elif win == 2:
        print (player2, "is victorious!")
    else:
        print ("It's a draw!")

  
    yesno = input("Would you like to play again?\n")
