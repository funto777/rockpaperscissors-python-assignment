# rock paper scissors game
import random
computerMove = random.choice(['rock', 'paper', 'scissors'])
player1 = input('what is your choice? Rock, paper or scissors: ')

print ('You picked', player1, 'and the computer picked', computerMove)

if player1 == computerMove:
    print('player1 picked ' + player1 + ' and computer picked ' + computerMove + ', it is a tie')
elif computerMove == 'scissors' and player1 == 'rock':
    print('computer picked scissors , you won')
elif computerMove == 'paper' and player1 == 'rock':
    print('computer picked paper , you lost')
elif computerMove == 'rock' and player1 == 'scissors':
    print('computer picked rock , you lost')
