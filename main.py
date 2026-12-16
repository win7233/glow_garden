import json, pygame, time, math

WIDTH, HEIGHT = 800,600

pygame.init()
displaySurface = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("title")


running = True
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
	pygame.display.flip()
	clock.tick(60)

pygame.quit()