import pygame
from circleshape import *
from constants import *
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0

        try:
            original_image = pygame.image.load("Levi.png")  # Optional player image
            self.base_image = pygame.transform.scale(original_image, (PLAYER_RADIUS * 2, PLAYER_RADIUS * 2))
            # Convert the image to a format that supports transparency
            self.base_image = self.base_image.convert_alpha()


            # Remove White Background
            self.base_image = self.remove_white_background(self.base_image)

        except pygame.error:
            self.base_image = None
    
    # in the player class
    def remove_white_background(self, image):
        """Remove background color"""
        transparent_image = image.copy()
        background_color = transparent_image.get_at((0, 0))[:3]
        
        for x in range(transparent_image.get_width()):
            for y in range(transparent_image.get_height()):
                pixel_color = transparent_image.get_at((x, y))[:3]
                
                if self.color_distance(pixel_color, (255, 255, 255)) < 50:
                    transparent_image.set_at((x, y), (0, 0, 0, 0))  # Transparent
        
        return transparent_image
    
    def color_distance(self, color1, color2):
        return sum(abs(a - b) for a, b in zip(color1, color2))
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        if self.base_image:
            rotated_image = pygame.transform.rotate(self.base_image, -self.rotation)
            rect = rotated_image.get_rect(center=(int(self.position.x), int(self.position.y)))
            screen.blit(rotated_image, rect)
        else:
            # Fallback to drawing a triangle if image loading fails
            pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.shoot_timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self):
        if self.shoot_timer > 0:
            return  # still cooling down

        self.shoot_timer = PLAYER_SHOOT_COOLDOWN
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation + 180) * PLAYER_SHOOT_SPEED
        