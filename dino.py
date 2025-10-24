import pygame
from random import randint

# Кольори
YELLOW = (200, 200, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

FPS = 50

# Запуск двигуна
pygame.init()
# Екран розміром 500 на 500
screen = pygame.display.set_mode((500, 500))

# Завантаження картинок
image_player = pygame.image.load("DinoRun1.png").convert_alpha()
image_cactus = ...
image_cloud = ...
image_ground = ...

# Загальний клас для усіх спрайтів
class Entity:
    def __init__(self, image, x, y):
        self.image = image
        self.rect = pygame.Rect(
            x, y, self.image.get_width(), self.image.get_height()
        )

    def draw(self, screen):
        screen.blit(self.image, (self.rect.left, self.rect.top))

# Створити клас гравця
class Player(Entity):
    GRAVITY = 0.7
    SPEED = 5
    JUMP_VELOCITY = 15

    def __init__(self, x, y):
        super().__init__(image_player, x, y)
        # дописати код:
        # максимальний y (max_y)
        # фізична швидкість (velocity)
        # чи в повітрі гравець (in_air)
   
        

    def update(self):
        keys = pygame.key.get_pressed()
        # дописати кнопки керування (ліво-право)
        # if keys[pygame.K_LEFT]:
       
        
        
        # дописати кнопку пропуск - стрибок
        
            
            
        # Перевірка висоти стрибка
        if self.in_air:
            self.rect.y -= self.velocity
            self.velocity -= self.GRAVITY
            if self.rect.y >= self.max_y:
                self.in_air = False
                self.rect.y = self.max_y

# Клас кактусу
class Cactus(Entity):
    SPEED = 2
    def __init__(self, x, y):
        super().__init__(image_cactus, x, y)

    def update(self):
        self.rect.x -= self.SPEED

# Створити клас Cloud (x =  500, y = randint(20, 300))








# Клас Environment для переміщення та видалення 
# об'єктів, що не взаємодіють з гравцем 
class Environment(Entity):
    def __init__(self, x, y):
        super().__init__(image_ground, x, y)
        self.ground_count = 0
        self.ground_count_max = 800
        self.clouds = []
        self.cloud_count = 0
        self.cloud_count_max = 100

    def update(self):
        self.rect.x -= 2
        # дописати рух землі і хмаринок
        
        

    def draw(self, screen):
        super().draw(screen)
        for c in self.clouds:
            c.draw(screen)

# Спавнер кактусів
class CactusGroup:
    def __init__(self):
        # лічильник кадрів від моменту останнього створення кактуса
        self.count = 0
        self.count_max = 0
        # список кактусів
        self.cactuses = []
        # бали
        self.score = 0

    def update(self):
        # Генерація нового кактуса через певний проміжок часу
        # від 150 до 250 кадрів.
        if self.count == 0:
            self.count_max = randint(150, 250)
        self.count += 1

        # Створення нового кактуса
        if self.count >= self.count_max:
            self.count = 0
            self.cactuses.append(Cactus(500, 400))
        
        # Оновлення та видалення кактусів
        for o in self.cactuses[:]:
            o.update()
            if o.rect.right < 0:
                self.cactuses.remove(o)
                self.score += 100
                print(self.score)

    def draw(self, screen):
        for o in self.cactuses:
            o.draw(screen)

# Ігрові об'єкти
cactus_group = CactusGroup()
player = Player(100, 380)
environment = Environment(0, 460)


clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill(WHITE)

    player.update()
    environment.update()
    cactus_group.update()

    environment.draw(screen)
    cactus_group.draw(screen)
    player.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
