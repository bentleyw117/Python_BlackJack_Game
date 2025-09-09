import os, random as rnd, pygame as p


# initializing pygame library
p.init()

# setting up window
width =  1800
height = 1000
screen = p.display.set_mode((width, height))
p.display.set_caption('Pygame BlackJack')

# paths
dirPath = os.path.dirname(os.path.realpath(__file__)) #finds current working directory and path to BlackJackGame file
cardPath = dirPath + '\\blackJackCards\\'
fontPath = dirPath + '\\fonts\\'

# all loaded images
faceDown = p.image.load(cardPath + 'face_down.png')
twoHearts = p.image.load(cardPath + '2_of_hearts.png')
threeHearts = p.image.load(cardPath + '3_of_hearts.png')
fourHearts = p.image.load(cardPath + '4_of_hearts.png')
fiveHearts = p.image.load(cardPath + '5_of_hearts.png')
sixHearts = p.image.load(cardPath + '6_of_hearts.png')
sevenHearts = p.image.load(cardPath + '7_of_hearts.png')
eightHearts = p.image.load(cardPath + '8_of_hearts.png')
nineHearts = p.image.load(cardPath + '9_of_hearts.png')
tenHearts = p.image.load(cardPath + '10_of_hearts.png')
aceHearts = p.image.load(cardPath + 'ace_of_hearts.png')
jackHearts = p.image.load(cardPath + 'jack_of_hearts.png')
queenHearts = p.image.load(cardPath + 'queen_of_hearts.png')
kingHearts = p.image.load(cardPath + 'king_of_hearts.png')
twoDiamonds = p.image.load(cardPath + '2_of_diamonds.png')
threeDiamonds = p.image.load(cardPath + '3_of_diamonds.png')
fourDiamonds = p.image.load(cardPath + '4_of_diamonds.png')
fiveDiamonds = p.image.load(cardPath + '5_of_diamonds.png')
sixDiamonds = p.image.load(cardPath + '6_of_diamonds.png')
sevenDiamonds = p.image.load(cardPath + '7_of_diamonds.png')
eightDiamonds = p.image.load(cardPath + '8_of_diamonds.png')
nineDiamonds = p.image.load(cardPath + '9_of_diamonds.png')
tenDiamonds = p.image.load(cardPath + '10_of_diamonds.png')
aceDiamonds = p.image.load(cardPath + 'ace_of_diamonds.png')
jackDiamonds = p.image.load(cardPath + 'jack_of_diamonds.png')
queenDiamonds = p.image.load(cardPath + 'queen_of_diamonds.png')
kingDiamonds = p.image.load(cardPath + 'king_of_diamonds.png')
twoSpades = p.image.load(cardPath + '2_of_spades.png')
threeSpades = p.image.load(cardPath + '3_of_spades.png')
fourSpades = p.image.load(cardPath + '4_of_spades.png')
fiveSpades = p.image.load(cardPath + '5_of_spades.png')
sixSpades = p.image.load(cardPath + '6_of_spades.png')
sevenSpades = p.image.load(cardPath + '7_of_spades.png')
eightSpades = p.image.load(cardPath + '8_of_spades.png')
nineSpades = p.image.load(cardPath + '9_of_spades.png')
tenSpades = p.image.load(cardPath + '10_of_spades.png')
aceSpades = p.image.load(cardPath + 'ace_of_spades.png')
jackSpades = p.image.load(cardPath + 'jack_of_spades.png')
queenSpades = p.image.load(cardPath + 'queen_of_spades.png')
kingSpades = p.image.load(cardPath + 'king_of_spades.png')
twoClubs = p.image.load(cardPath + '2_of_clubs.png')
threeClubs = p.image.load(cardPath + '3_of_clubs.png')
fourClubs = p.image.load(cardPath + '4_of_clubs.png')
fiveClubs = p.image.load(cardPath + '5_of_clubs.png')
sixClubs = p.image.load(cardPath + '6_of_clubs.png')
sevenClubs = p.image.load(cardPath + '7_of_clubs.png')
eightClubs = p.image.load(cardPath + '8_of_clubs.png')
nineClubs = p.image.load(cardPath + '9_of_clubs.png')
tenClubs = p.image.load(cardPath + '10_of_clubs.png')
aceClubs = p.image.load(cardPath + 'ace_of_clubs.png')
jackClubs = p.image.load(cardPath + 'jack_of_clubs.png')
queenClubs = p.image.load(cardPath + 'queen_of_clubs.png')
kingClubs = p.image.load(cardPath + 'king_of_clubs.png')

# deck dictionary
deck =  {
	"Ah": [ aceHearts, 2, 11 ],
	"2h": [twoHearts, 2, 2 ],
	"3h": [ threeHearts, 2, 3 ],
	"4h": [ fourHearts, 2, 4 ],
	"5h": [ fiveHearts, 2, 5 ],
	"6h": [ sixHearts, 2, 6 ],
	"7h": [ sevenHearts, 2, 7 ],
	"8h": [ eightHearts, 2, 8 ],
	"9h": [ nineHearts, 2, 9 ],
	"10h": [ tenHearts, 2, 10 ],
	"Jh": [ jackHearts, 2, 10 ],
	"Qh": [ queenHearts, 2, 10 ],
	"Kh": [ kingHearts, 2, 10 ],
	
	"Ad": [ aceDiamonds, 2, 11 ],
	"2d": [ twoDiamonds, 2, 2 ],
	"3d": [ threeDiamonds, 2, 3 ],
	"4d": [ fourDiamonds, 2, 4 ],
	"5d": [ fiveDiamonds, 2, 5 ],
	"6d": [ sixDiamonds, 2, 6 ],
	"7d": [ sevenDiamonds, 2, 7 ],
	"8d": [ eightDiamonds, 2, 8 ],
	"9d": [ nineDiamonds, 2, 9 ],
	"10d": [ tenDiamonds, 2, 10 ],
	"Jd": [ jackDiamonds, 2, 10 ],
	"Qd": [ queenDiamonds, 2, 10 ],
	"Kd": [ kingDiamonds, 2, 10 ],

	"As": [ aceSpades, 2, 11 ],
	"2s": [ twoSpades, 2, 2 ],
	"3s": [ threeSpades, 2, 3 ],
	"4s": [ fourSpades, 2, 4 ],
	"5s": [ fiveSpades, 2, 5 ],
	"6s": [ sixSpades, 2, 6 ],
	"7s": [ sevenSpades, 2, 7 ],
	"8s": [ eightSpades, 2, 8 ],
	"9s": [ nineSpades, 2, 9 ],
	"10s": [ tenSpades, 2, 10 ],
	"Js": [ jackSpades, 2, 10 ],
	"Qs": [ queenSpades, 2, 10 ],
	"Ks": [ kingSpades, 2, 10 ],
	
	"Ac": [ aceClubs, 2, 11 ],
	"2c": [ twoClubs, 2, 2 ],
	"3c": [ threeClubs, 2, 3 ],
	"4c": [ fourClubs, 2, 4 ],
	"5c": [ fiveClubs, 2, 5 ],
	"6c": [ sixClubs, 2, 6 ],
	"7c": [ sevenClubs, 2, 7 ],
	"8c": [ eightClubs, 2, 8 ],
	"9c": [ nineClubs, 2, 9 ],
	"10c": [ tenClubs, 2, 10 ],
	"Jc": [ jackClubs, 2, 10 ],
	"Qc": [ queenClubs, 2, 10 ],
	"Kc": [ kingClubs, 2, 10 ] 
}

# important variables
dealerHand = []
dealerScore = 0
userHand = []
userScore = 0
chips = 500
bet = 0
rec25 = p.Rect(75 , 730, 100, 100)
rec50 = p.Rect(200, 730, 100, 100)
rec100 = p.Rect(325 , 730, 100, 100)
cardOrder = []
usableCards = []
aces = ['Ah', 'Ad', 'As', 'Ac']
startDeal = False
hit = False
stand = False
playerTurn = False
revealDealer = False
userBlackJack = False
dealerBlackJack = False
push = False
userBust = False
dealerBust = False
Standing = False
checkNewGame = False
betsClosed = False
gameOver = False

# function that allows text to be displayed on screen
def drawText(text, font, size, color, x, y):
	if font == 'miloniaFont':
		miloniaFont = p.font.Font(fontPath + 'MiloniaRegular.ttf', size)
		textImage = miloniaFont.render(text, True, color)
	elif font == 'casinoFont':
		casinoFont = p.font.Font(fontPath + 'Casino.ttf', size)
		textImage = casinoFont.render(text, True, color)
	elif font == 'multCasinoFont':
		multCasinoFont = p.font.Font(fontPath + 'MultCasino.ttf', size)
		textImage = multCasinoFont.render(text, True, color)
	elif font == 'summerCowboyFont':
		summerCowboyFont = p.font.Font(fontPath + 'SummerCowboy.ttf', size)
		textImage = summerCowboyFont.render(text, True, color)
	elif font == 'pointsFont':
		pointsFont = p.font.Font(fontPath + 'Points.ttf', size)
		textImage = pointsFont.render(text, True, color)
	screen.blit(textImage, (x, y))


# function that deals cards to player and dealer, while removing that card from deck
def deal():
	count = 0
	for i in range(2):
		userHand.append(rnd.choice(list(usableCards)))
		cardOrder.append(userHand[count])
		dealerHand.append(rnd.choice(list(usableCards)))
		cardOrder.append(dealerHand[count])
		count += 1
	# removes drawn cards from deck
	for card in cardOrder:
		deck[card][1] -= 1


# function that caculates the score of given hand based on their current hands
def calcScore(hand):
	handScore = 0
	acesCount = 0
	
	# counts the number of aces in a hand
	for ace in aces:
		acesCount += hand.count(ace)
	
	# compares each card in hand to each card in deck, if they match, the value of the card is added to score
	for card in hand:
		for key in deck.keys():
			if card == key:
				handScore += deck[key][2]

	# for identifying if the ace value needs to be one to avoid bust
	if handScore > 21 and acesCount > 0:
		for i in range(acesCount): # Evaluates each ace in hand if multiple
			if handScore > 21: # Identifies if score it too high
				handScore -= 10 # Deducts value to 1 instead of 11
	return handScore # Returns the total score of a hand as tuple


# function that draws cards onto the screen
def blitCards(user, dealer, reveal, standing):
	for i in range(len(user)):
		screen.blit(deck[user[i]][0], (800 + 50 * i, 680 - 40 * i))
	firstDealerCard = True
	for i in range(len(dealer)):
		if reveal and standing:
			screen.blit(deck[dealer[i]][0], (800 + 50 * i, 80))
		else:
			if firstDealerCard:
				screen.blit(faceDown, (800, 80))
				firstDealerCard = False
			elif not firstDealerCard:
				screen.blit(deck[dealer[i]][0], (800 + 50 * i, 80))


def createUsableDeck():
	usableCards.clear()
	for card in deck.keys():
		if deck[card][1] > 0:
			for i in range(deck[card][1]):
				usableCards.append(card)
	if len(usableCards) <= 20:
		for key in deck.keys():
			deck[key][1] = 2


def Hit(hand):
	hand.append(rnd.choice(list(usableCards)))
	deck[hand[-1]][1] -= 1


def checkEndGame():
	if push:
		drawText('Push! Money Back', 'multCasinoFont', 100, (213, 34, 36), 440, 400)
		return True
	elif userBlackJack:
		drawText('BlackJack! You win', 'multCasinoFont', 100, (213, 34, 36), 420, 400)
		return True
	elif dealerBlackJack:
		drawText('Dealer BlackJack! You lose', 'multCasinoFont', 80, (213, 34, 36), 390, 400)
		return True
	elif userBust:
		drawText('Bust! You lose', 'multCasinoFont', 100, (213, 34, 36), 500, 400)
		return True
	elif dealerBust:
		drawText('Dealer Bust! You win', 'multCasinoFont', 100, (213, 34, 36), 400, 400)
		return True
	elif Standing:
		if userScore > dealerScore:
			drawText(f'Dealer has {dealerScore}, You win!', 'multCasinoFont', 100, (213, 34, 36), 390, 400)
			return True
		else:
			drawText(f'Dealer has {dealerScore}, You lose!', 'multCasinoFont', 100, (213, 34, 36), 390, 400)
			return True
	return False


# game loop
run = True
while run:
	# check for mouse click on x
	for event in p.event.get():
		if event.type == p.QUIT:
			run = False
		if not gameOver:
			if not betsClosed:
				if event.type == p.MOUSEBUTTONDOWN:
					if rec25.collidepoint(event.pos):
						bet = 25
						chips -= bet
						betsClosed = True
						startDeal = True
					elif rec50.collidepoint(event.pos):
						if chips < 50:
							pass
						else:
							bet = 50
							chips -= bet
							betsClosed = True
							startDeal = True
					elif rec100.collidepoint(event.pos):
						if chips < 100:
							pass
						else:
							bet = 100
							chips -= bet
							betsClosed = True
							startDeal = True
			if playerTurn:
				if event.type == p.KEYDOWN:
					if event.key == p.K_h:
						hit = True
					if event.key == p.K_s:
						stand = True
			if checkNewGame:
				if event.type == p.KEYDOWN:
					if event.key == p.K_p:
						betsClosed = False
						checkNewGame = False
						revealDealer = False
						userBlackJack = False
						dealerBlackJack = False
						push = False
						userBust = False
						dealerBust = False
						Standing = False
						cardOrder.clear()
						dealerHand.clear()
						userHand.clear()

	# make screen green
	screen.fill('green4')
		
	drawText('Welcome to BlackJack', 'casinoFont', 72, (0, 0, 0), 500, 0)
	drawText('Acheive 1000 chips to win', 'summerCowboyFont', 68, (0, 0, 0), 20, 100) # can have option to keep playing even after winning
	p.draw.line(screen, 'firebrick', (10, 160), (650, 160), width=10)
	drawText('H: Hit', 'summerCowboyFont', 68, (0, 0, 0), 20, 200)
	drawText('S: Stand', 'summerCowboyFont', 68, (0, 0, 0), 20, 275)
	drawText('P: Play Again', 'summerCowboyFont', 68, (0, 0, 0), 20, 350)
	drawText(f'Chips {chips}', 'summerCowboyFont', 68, (0, 0, 0), 130, 520)
	drawText(f'Bet {bet}', 'summerCowboyFont', 100, (0, 0, 0), 150, 620)
	p.draw.rect(screen, 'deepskyblue1', rec25)
	p.draw.rect(screen, 'chartreuse3', rec50)
	p.draw.rect(screen, 'crimson', rec100)
	drawText('25', 'pointsFont', 72, (0, 0, 0), 80, 735)
	drawText('50', 'pointsFont', 72, (0, 0, 0), 205, 735)
	drawText('100', 'pointsFont', 52, (0, 0, 0), 325, 745)

	if betsClosed:	
		createUsableDeck()

		if startDeal:
			deal()
			startDeal = False
			Standing = False
			playerTurn = True

			# can later make a button 'play' or key press to start game
			# this would determine playerActive boolean
			# this would just be nice functionality for only the start of the game
			# that way delt cards wouldn't just be delt right as you run the program

		blitCards(userHand, dealerHand, revealDealer, Standing)
		userScore = calcScore(userHand)
		dealerScore = calcScore(dealerHand)

		# shows users score
		drawText(f'You have {userScore}', 'miloniaFont', 48, (0, 0, 0), 500, 600)
		
		# for identifying blackjack
		if len(userHand) == 2 and len(dealerHand) == 2:
			if userScore == 21 and dealerScore == 21:
				push = True
				playerTurn = False
				Standing = True
				revealDealer = True
			elif userScore == 21:
				userBlackJack = True
				playerTurn = False
				Standing = True
				revealDealer = True
			elif dealerScore == 21:
				dealerBlackJack = True
				playerTurn = False
				Standing = True
				revealDealer = True
			
		# check bust
		if userScore > 21:
			userBust = True
			stand = True
			playerTurn = False
			revealDealer = True
			
		# hit and stand
		if hit:
			Hit(userHand)
			hit = False
		if stand:
			stand = False
			playerTurn = False
			Standing = True
			revealDealer = True
			while dealerScore < 17:
				Hit(dealerHand)
				dealerScore = calcScore(dealerHand)
			if userScore == dealerScore:
				push = True
		
		# check dealer bust
		if dealerScore > 21:
			dealerBust = True

		checkNewGame = checkEndGame()
		if checkNewGame:
			if push:
				chips += bet
				bet = 0
			elif userBlackJack:
				chips += bet * 3
				bet = 0
			elif dealerBlackJack:
				bet = 0
				if chips <= 0:
					chips = 0
					gameOver = True
			elif userBust:
				bet = 0
				if chips <= 0:
					chips = 0
					gameOver = True
			if dealerBust:
					chips += bet * 2
					bet = 0
			elif Standing:
				if userScore > dealerScore:
					chips += bet * 2
					bet = 0
				else:
					bet = 0
					if chips <= 0:
						chips = 0
						gameOver = True
			if gameOver:
				rectangle = p.Rect(530, 175, 800, 175)
				p.draw.rect(screen, 'black', rectangle)
				drawText('GAME OVER', 'casinoFont', 150, (210, 1, 3), 550, 200)

			
	p.display.update()
	

# quit pygame
p.quit()
