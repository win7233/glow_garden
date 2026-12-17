
import json, pygame, time, math

WIDTH, HEIGHT = 800,600

pygame.init()
displaySurface = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("title")
FPS = 60

class Player:
	def __init__(self):
		"""
		initialize hidden player x and y variables
		initializes speed and radius variables
		creates a list of lightLevel colours that the player will go down to get darker as it spends time away from the tree
		"""
		self._x = WIDTH/2
		self._y = HEIGHT/2
		self._speed = 8
		self._radius = 8
		self._timeAwayFromTree_frames = 0
		self._lightLevels = [
			"lightsteelblue1",
			"lightsteelblue3",
			"lightsteelblue4",
			"lightskyblue4"
		]
		self._currentLightLevel = 0
		self._priorLightLevelSwitchTime = 0
		self._lightChangeDelay = 10
	# === PROPERTIES===
	@property
	def x(self):
		return self._x
	@property
	def y(self):
		return self._y
	@property
	def radius(self): 
		"""
		exists collision things can read the radius without permission to change it
		"""
		return self._radius
	@property
	def timeAwayFromTree(self):
		return self._timeAwayFromTree_frames // FPS
	# === SETTERS ===
	# setters set the x and y but only allow positions within the displaySurface
	@x.setter
	def x(self,other):
		self._x = max(0,min(other,WIDTH))
	@y.setter
	def y(self,other):
		self._y = max(0,min(other,HEIGHT))
	# === OTHER METHODS ===
	def update(self):
		self.positionUpdate()
		self.lightLevelUpdate()

	def positionUpdate(self):
		"""
		updates the players position using pygame.key.get_pressed to check what keys are being pressed
		"""
		keys = pygame.key.get_pressed()
		# move left/right
		if keys[pygame.K_LEFT]:
			self.x -= self._speed
		if keys[pygame.K_RIGHT]:
			self.x += self._speed
		# move up/down
		if keys[pygame.K_UP]:
			self.y -= self._speed
		if keys[pygame.K_DOWN]:
			self.y += self._speed

	def lightLevelUpdate(self):
		self._timeAwayFromTree_frames += 1
		print(self.timeAwayFromTree)
		# if the current light level is the last one in the list
		if self._lightLevels[self._currentLightLevel] == self._lightLevels[-1]:
			# reset everything
			self._priorLightLevelSwitchTime = 10
			self._currentLightLevel = 0
			self._timeAwayFromTree_frames = 0
			self._x = WIDTH/2
			self._y = HEIGHT/2
		# if its been longer than or exactly self._lightChangeDelay seconds since the players last light change
		if self.timeAwayFromTree >= self._priorLightLevelSwitchTime + self._lightChangeDelay:
			# move the current light level down the list
			self._currentLightLevel += 1
			# set the prior switch time to now, so this happens again in self._lightChangeDelay seconds
			self._priorLightLevelSwitchTime = self.timeAwayFromTree


	def draw(self, displaySurface):
		"""checks self._lightLevels for the correct colour to draw then draws a circle at the players position"""
		colour = self._lightLevels[self._currentLightLevel]
		pygame.draw.circle(displaySurface, colour , (self.x, self.y), self._radius)

player = Player()
def main():
	running = True
	while running:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
		displaySurface.fill("black")
		player.update()
		player.draw(displaySurface)
		pygame.display.flip()
		clock.tick(FPS)
	pygame.quit()

main()