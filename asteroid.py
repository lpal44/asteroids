import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
            
        try: 
            original_image = pygame.image.load("Dobby.png")
            image_size = int(radius * 2)
            self.image = pygame.transform.scale(original_image, (image_size, image_size))
            # Convert the image to a format that supports transparency
            self.image = self.image.convert_alpha()

            # Remove White Background
            self.image = self.remove_white_background(self.image)

        except pygame.error:
            self.image = None
            print("Error loading image, using default circle instead.")
    
    def remove_white_background(self, image):
        """Remove white background and make it transparent"""
        # Create a copy of the image
        transparent_image = image.copy()
        
        # Get the color of the top-left pixel (assuming it's background)
        background_color = transparent_image.get_at((0, 0))[:3]  # Get RGB, ignore alpha
        
        # Loop through all pixels
        for x in range(transparent_image.get_width()):
            for y in range(transparent_image.get_height()):
                pixel_color = transparent_image.get_at((x, y))[:3]
                
                # If pixel is close to background color (white or light colors)
                if self.color_distance(pixel_color, (255, 255, 255)) < 50:  # Adjust threshold as needed
                    transparent_image.set_at((x, y), (0, 0, 0, 0))  # Make transparent
        
        return transparent_image
    
    def color_distance(self, color1, color2):
        # Calculate distance between two colors
        return sum(abs(a - b) for a, b in zip(color1, color2))

    def draw(self, screen):
        if self.image:
            rect = self.image.get_rect(center=(int(self.position.x), int(self.position.y)))
            screen.blit(self.image, rect)
        else:
            # Fallback to drawing a circle if image loading fails
            pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()  # Remove the current asteroid
        if self.radius <= ASTEROID_MIN_RADIUS:
            return  # Don't split if already at minimum size
            
        random_angle = random.uniform(20, 50)
        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)
        # Create two smaller asteroids

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = a * 1.2
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = b * 1.2