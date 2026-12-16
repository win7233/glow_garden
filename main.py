
import json, pygame, time, math

WIDTH, HEIGHT = 800,600

pygame.init()
displaySurface = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("title")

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
		self._lightLevels = [
			"lightsteelblue1",
			"lightsteelblue3",
			"lightsteelblue4",
			"lightskyblue4"
		]
		self._currentLightLevel = self._lightLevels[0]
	# === PROPERTIES===
	@property
	def x(self):
		return self._x
	@property
	def y(self):
		return self._y
	@property
	def radius(self): # so collision things can read the radius without permission to change it
		return self._radius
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

	def draw(self, displaySurface):
		pygame.draw.circle(displaySurface, self._currentLightLevel , (self.x, self.y), self._radius)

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
		clock.tick(60)
	pygame.quit()

main()