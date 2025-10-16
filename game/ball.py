import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        self.paddle_sound = pygame.mixer.Sound("sounds/paddle.wav")
        self.wall_sound = pygame.mixer.Sound("sounds/wall.wav")
        self.score_sound = pygame.mixer.Sound("sounds/score.wav")


    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1

    def check_collision(self, player, ai):
        ball_rect = self.rect()

        # Collision with player paddle (left)
        if ball_rect.colliderect(player.rect()):
            self.velocity_x = abs(self.velocity_x)  # always move right after hit
            self.x = player.x + player.width  # push ball outside the paddle

     # Collision with AI paddle (right)
        elif ball_rect.colliderect(ai.rect()):
            self.velocity_x = -abs(self.velocity_x)  # always move left after hit
            self.x = ai.x - self.width  # push ball outside the paddle


    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
