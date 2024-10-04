import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up the main display surface
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Draw Shapes on Surfaces Example")

# Define some colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Create a surface for drawing shapes
shapes_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)

# Function to draw shapes on the shapes surface
def draw_shapes():
    # Fill the surface with a transparent color
    shapes_surface.fill((0, 0, 0, 0))  # Fill with transparent color

    # Draw a rectangle
    pygame.draw.rect(shapes_surface, RED, (50, 50, 200, 100))

    # Draw a circle
    pygame.draw.circle(shapes_surface, GREEN, (400, 300), 75)

    # Draw a line
    pygame.draw.line(shapes_surface, BLUE, (600, 100), (600, 500), 5)

# Main game loop
running = True
draw_shapes()  # Draw shapes before entering the game loop

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the screen
    screen.fill(WHITE)

    # Blit the shapes surface onto the main screen
    screen.blit(shapes_surface, (0, 0))

    # Update the display
    pygame.display.flip()

pygame.quit()
sys.exit()
