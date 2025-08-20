import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = SHOT_RADIUS

        try:
            original_image = pygame.image.load("Greenie.png")
            image_size = int(SHOT_RADIUS * 8)
            self.image = pygame.transform.scale(original_image, (image_size, image_size))
            self.image = self.image.convert_alpha()

            # Remove White Background
            self.image = self.remove_white_background(self.image)

        except pygame.error:
            self.image = None
            print("Error loading image, using default circle instead.")
            
    def remove_white_background(self, image):
        """Remove background and make it transparent or black"""
        transparent_image = image.copy()
        background_color = transparent_image.get_at((0, 0))[:3]
        
        for x in range(transparent_image.get_width()):
            for y in range(transparent_image.get_height()):
                pixel_color = transparent_image.get_at((x, y))[:3]
                
                # Remove white/light backgrounds
                if self.color_distance(pixel_color, (255, 255, 255)) < 50:
                    # Option 1: Make transparent
                    transparent_image.set_at((x, y), (0, 0, 0, 0))
                    # Option 2: Make black (uncomment line below and comment line above)
                    # transparent_image.set_at((x, y), (0, 0, 0, 255))
        
        return transparent_image
    
    def color_distance(self, color1, color2):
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