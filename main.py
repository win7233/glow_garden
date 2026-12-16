
import json, pygame, time, math

WIDTH, HEIGHT = 800,600

pygame.init()
displaySurface = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("title")

class Player:
	def __init__(self):
		"""
		initialize hidden x and y variables for player
		also initializes speed and radius variables
		"""
		self._x = WIDTH/2
		self._y = HEIGHT/2
		self.speed = 8
		self.radius = 12
	# === PROPERTIES===
	@property
	def x(self):
		return self._x
	@property
	def y(self):
		return self._y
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
			self.x -= self.speed
		if keys[pygame.K_RIGHT]:
			self.x += self.speed
		# move up/down
		if keys[pygame.K_UP]:
			self.y -= self.speed
		if keys[pygame.K_DOWN]:
			self.y += self.speed

	def draw(self, displaySurface):
		pygame.draw.circle(displaySurface, "red", (self.x, self.y), self.radius)

player = Player()
def main():
	running = True
	while running:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
		displaySurface.fill("white")
		player.update()
		player.draw(displaySurface)
		pygame.display.flip()
		clock.tick(60)
	pygame.quit()

main()