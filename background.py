import pygame

class Background(pygame.sprite.Sprite):
    def  __init__(self,img_path, location):
        super().__init__()
        self.image = pygame.image.load(img_path).convert()
        self.rect = self.image.get_rect()
        self.rect.left, self.rect.top = location

    def set_transparency(self, value):
        self.image.set_alpha(value)