import pygame, sys, os, random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kobus Level 1 — Q3: Die dief")
clock = pygame.time.Clock()
FPS = 60

#COLORS 
WHITE = (255, 255, 255)
INK   = (24, 26, 30)
BLUE  = (72, 120, 200)
GREEN = (50, 200, 110)
GOLD  = (240, 210, 60)
RED   = (200, 50, 50)

# LOAD HELPERS 
def load_image(path, size, color):
    """Try to load an image; fallback = colored square."""
    if os.path.exists(path):
        try:
            img = pygame.image.load(path).convert_alpha()
            return pygame.transform.smoothscale(img, size)
        except Exception:
            pass
    surf = pygame.Surface(size, pygame.SRCALPHA)
    surf.fill(color)
    return surf

def try_music(path):
    """Try to load & play background music."""
    if os.path.exists(path):
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.play(-1)
            return True
        except Exception:
            return False
    return False

# ASSETS 
BASE_DIR = os.path.dirname(__file__)
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

bg = load_image(os.path.join(ASSETS_DIR, "Background.png"), (WIDTH, HEIGHT), BLUE)
player_img = load_image(os.path.join(ASSETS_DIR, "Peter1.png"), (32, 32), GREEN)
thief_img  = load_image(os.path.join(ASSETS_DIR, "thief.png"), (32, 32), RED)
music_on = try_music(os.path.join(ASSETS_DIR, "a-video-game-248444.mp3"))

# CLASSES 
class Player:
    """Learner avatar — moves around collecting ideas."""
    def __init__(self):
        self.image = player_img
        self.rect = self.image.get_rect(center=(WIDTH//2, HEIGHT//2))
        self.speed = 4

    def update(self, keys):
        dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed
        self.rect.clamp_ip(screen.get_rect())

    def draw(self, surf):
        surf.blit(self.image, self.rect)

class Thief:
    """Red thieves (distractions) that move diagonally and bounce."""
    def __init__(self):
        self.surf = thief_img
        self.rect = self.surf.get_rect(center=(random.randint(60, WIDTH-60),
                                               random.randint(60, HEIGHT-60)))
        self.vx = random.choice([-3, 3])
        self.vy = random.choice([-3, 3])
        self.thought = random.choice([
            "Check your phone!", "Take a break!", "Scroll a bit?",
            "Watch a video?", "Just 5 more minutes..."
        ])
        self.timer = 0  # message timer

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        if self.rect.left <= 0 or self.rect.right >= WIDTH: self.vx *= -1
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT: self.vy *= -1
        self.timer += 1
        if self.timer > 600:
            self.timer = 0
            self.thought = random.choice([
                "Open TikTok?", "Nap time?", "Lose focus?", "You’re tired..."
            ])

    def draw(self, surf):
        surf.blit(self.surf, self.rect)
        if self.timer < 120:  # show brief “whisper”
            font = pygame.font.Font(None, 22)
            text = font.render(self.thought, True, WHITE)
            surf.blit(text, (self.rect.x - 10, self.rect.y - 20))

class Idea:
    """Gold squares — collect to gain focus and knowledge."""
    def __init__(self):
        self.rect = pygame.Rect(
            random.randint(40, WIDTH-40),
            random.randint(40, HEIGHT-40),
            20, 20
        )
        self.alpha = 200
        self.fade_dir = 3

    def update(self):
        """Simple pulsing glow effect."""
        self.alpha += self.fade_dir
        if self.alpha >= 255 or self.alpha <= 150:
            self.fade_dir *= -1

    def draw(self, surf):
        glow = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        glow.fill(GOLD)                 # RGB fill
        glow.set_alpha(int(self.alpha)) # per-surface alpha (works across pygame versions)
        surf.blit(glow, self.rect)

# LEVELS 
LEVELS = [
    {"thieves": 3, "ideas": 5, "time": 50},
    {"thieves": 4, "ideas": 6, "time": 45},
    {"thieves": 5, "ideas": 7, "time": 40},
    {"thieves": 6, "ideas": 8, "time": 35},
]
TARGET_SCORES = [5, 11, 18, 26]
def target_for_level(i): return TARGET_SCORES[i]

# GAME STATE 
class Game:
    def __init__(self):
        self.font = pygame.font.Font(None, 30)
        self.message_font = pygame.font.Font(None, 26)
        self.reset()

    def reset(self):
        """Start from Level 1 with default stats."""
        self.level = 0
        self.score = 0
        self.lives = 3
        self.paused = False
        self.win = False
        self.game_over = False
        self.timer = LEVELS[self.level]["time"]
        self._sec = 0
        self.player = Player()
        self.thieves = []
        self.ideas = []
        self.message = "Level 1 — Stay Focused!"
        self.msg_timer = 90
        self.spawn_level()

    def spawn_level(self):
        cfg = LEVELS[self.level]
        self.timer = cfg["time"]
        self.thieves = [Thief() for _ in range(cfg["thieves"])]
        self.ideas = [Idea()  for _ in range(cfg["ideas"])]

    def next_level(self):
        if self.score >= target_for_level(self.level):
            if self.level + 1 < len(LEVELS):
                self.level += 1
                self.message = f"Level {self.level+1} — Focus Deepens!"
                self.msg_timer = 90
                self.spawn_level()
            else:
                self.win = True
                self.game_over = True

    def update_timer(self, dt):
        self._sec += dt
        if self._sec >= 1:
            self.timer -= 1
            self._sec = 0
            if self.timer <= 0:
                self.lives -= 1
                self.message = "Time slipped away!"
                self.msg_timer = 90
                if self.lives <= 0:
                    self.game_over = True
                else:
                    self.timer = LEVELS[self.level]["time"]
                    self.player.rect.center = (WIDTH//2, HEIGHT//2)

    def draw_hud(self):
        """Top bar with score and stats."""
        text = f"Level {self.level+1}/{len(LEVELS)} | Ideas {self.score}/{target_for_level(self.level)} | Lives {self.lives} | Time {max(0,self.timer)}"
        bar = pygame.Surface((WIDTH, 34))
        bar.fill(INK)
        screen.blit(bar, (0, 0))
        screen.blit(self.font.render(text, True, WHITE), (10, 7))
        if self.msg_timer > 0 and self.message:
            msg_surf = self.message_font.render(self.message, True, GOLD)
            screen.blit(msg_surf, (WIDTH//2 - msg_surf.get_width()//2, 50))
            self.msg_timer -= 1

#MAIN  
def main():
    game = Game()

    while True:
        dt = clock.tick(FPS) / 1000

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if e.key == pygame.K_p and not game.game_over:
                    game.paused = not game.paused
                if e.key == pygame.K_RETURN and game.game_over:
                    game.reset()
                if e.key == pygame.K_m:
                    if pygame.mixer.music.get_busy():
                        pygame.mixer.music.stop()
                    elif music_on:
                        pygame.mixer.music.play(-1)

        if not game.game_over and not game.paused:
            keys = pygame.key.get_pressed()
            game.player.update(keys)
            for t in game.thieves: t.update()
            for idea in game.ideas: idea.update()
            game.update_timer(dt)

            # Collecting ideas
            for idea in game.ideas[:]:
                if game.player.rect.colliderect(idea.rect):
                    game.ideas.remove(idea)
                    game.score += 1
                    game.message = random.choice(["Focus Gained!", "Insight Found!", "Stay Sharp!"])
                    game.msg_timer = 90

            # Collision with thieves
            for t in game.thieves:
                if game.player.rect.colliderect(t.rect):
                    game.lives -= 1
                    game.message = "Distraction hit!"
                    game.msg_timer = 90
                    if game.lives <= 0:
                        game.game_over = True
                    else:
                        game.player.rect.center = (WIDTH//2, HEIGHT//2)

            if not game.ideas and not game.game_over:
                game.ideas = [Idea() for _ in range(3)]

            game.next_level()

        # Drawing elements
        screen.blit(bg, (0, 0))
        for idea in game.ideas: idea.draw(screen)
        for t in game.thieves: t.draw(screen)
        game.player.draw(screen)
        game.draw_hud()

        if game.paused and not game.game_over:
            msg = game.font.render("Paused (P to Resume)", True, WHITE)
            screen.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2 - 20))

        if game.game_over:
            title = "You Win!" if game.win else "Game Over"
            t = game.font.render(title, True, WHITE)
            tip = game.font.render("Press Enter to Restart, Esc to Quit", True, WHITE)
            screen.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2 - 40))
            screen.blit(tip, (WIDTH//2 - tip.get_width()//2, HEIGHT//2))

        pygame.display.flip()

if __name__ == "__main__":
    main()
