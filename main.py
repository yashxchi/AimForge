import math
import random
import sys
from pathlib import Path
import pygame

WIDTH, HEIGHT = 1280, 720
FPS = 144
SESSION_SECONDS = 60
TARGET_RADIUS = 27
BG = (13, 16, 23)
PANEL = (22, 27, 37)
PANEL_LIGHT = (29, 36, 49)
WHITE = (238, 242, 248)
MUTED = (137, 149, 168)
ACCENT = (92, 220, 170)
RED = (255, 91, 105)
YELLOW = (255, 205, 94)


class AimForge:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("AimForge | Flick Training")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("segoeui", 22)
        self.small = pygame.font.SysFont("segoeui", 16)
        self.medium = pygame.font.SysFont("segoeui", 30, bold=True)
        self.large = pygame.font.SysFont("segoeui", 56, bold=True)
        self.watermark_font = pygame.font.SysFont("segoeui", 14, bold=True)
        self.load_sounds()
        self.state = "menu"
        self.reset_stats()
        self.target = None
        self.spawn_target()
        pygame.mouse.set_visible(False)

    def load_sounds(self):
        """Load optional MP3 sound effects from the same folder as main.py."""
        self.sounds = {}

        try:
            pygame.mixer.init()
        except pygame.error as exc:
            print(f"[Audio] Audio is unavailable: {exc}")
            return

        sound_files = {
            "bullet": "bullet.mp3",
            "hit": "hit.mp3",
            "miss": "miss.mp3",
        }

        for sound_name, filename in sound_files.items():
            sound_path = Path(__file__).resolve().parent / filename
            if not sound_path.exists():
                print(f"[Audio] Optional sound not found: {filename}")
                continue

            try:
                sound = pygame.mixer.Sound(str(sound_path))
                sound.set_volume(0.65)
                self.sounds[sound_name] = sound
                print(f"[Audio] Loaded {filename}")
            except pygame.error as exc:
                print(f"[Audio] Could not load {filename}: {exc}")
                print("[Audio] Check that it is a valid MP3 supported by your Pygame/SDL_mixer build.")

    def play_sound(self, sound_name):
        sound = self.sounds.get(sound_name)
        if sound:
            sound.play()

    def draw_watermark(self):
        """Display creator branding consistently on every screen."""
        w, h = self.screen.get_size()
        label = self.watermark_font.render("YASHXCHI", True, (105, 119, 139))
        self.screen.blit(label, (w - label.get_width() - 28, h - 27))

    def reset_stats(self):
        self.score = 0
        self.hits = 0
        self.misses = 0
        self.start_ticks = 0
        self.elapsed = 0.0
        self.reaction_times = []

    def bounds(self):
        w, h = self.screen.get_size()
        return pygame.Rect(28, 112, w - 56, h - 150)

    def spawn_target(self):
        area = self.bounds()
        r = TARGET_RADIUS
        x = random.randint(area.left + r + 8, max(area.left + r + 8, area.right - r - 8))
        y = random.randint(area.top + r + 8, max(area.top + r + 8, area.bottom - r - 8))
        self.target = (x, y, pygame.time.get_ticks())

    def start_game(self):
        self.reset_stats()
        self.state = "playing"
        self.start_ticks = pygame.time.get_ticks()
        self.spawn_target()

    def finish_game(self):
        self.state = "results"
        self.target = None

    def accuracy(self):
        total = self.hits + self.misses
        return (self.hits / total * 100) if total else 0.0

    def draw_text(self, text, font, color, x, y, center=False):
        surf = font.render(str(text), True, color)
        rect = surf.get_rect()
        if center:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)
        self.screen.blit(surf, rect)

    def draw_background(self):
        self.screen.fill(BG)
        w, h = self.screen.get_size()
        # Subtle training-grid background
        grid_color = (23, 29, 40)
        for x in range(0, w, 40):
            pygame.draw.line(self.screen, grid_color, (x, 0), (x, h), 1)
        for y in range(0, h, 40):
            pygame.draw.line(self.screen, grid_color, (0, y), (w, y), 1)

    def draw_header(self, title="AIMFORGE"):
        w, _ = self.screen.get_size()
        self.draw_text(title, self.medium, WHITE, 30, 24)
        self.draw_text("FLICK TRAINING", self.small, ACCENT, 32, 63)
        pygame.draw.line(self.screen, (48, 58, 73), (28, 94), (w - 28, 94), 1)

    def draw_stat_card(self, x, y, width, label, value, color=WHITE):
        rect = pygame.Rect(x, y, width, 66)
        pygame.draw.rect(self.screen, PANEL, rect, border_radius=10)
        self.draw_text(label.upper(), self.small, MUTED, x + 14, y + 9)
        self.draw_text(value, self.medium, color, x + 14, y + 29)

    def draw_target(self):
        if not self.target:
            return
        x, y, _ = self.target
        pygame.draw.circle(self.screen, (48, 20, 29), (x, y), TARGET_RADIUS + 7)
        pygame.draw.circle(self.screen, RED, (x, y), TARGET_RADIUS)
        pygame.draw.circle(self.screen, (255, 185, 190), (x, y), TARGET_RADIUS - 7, 2)
        pygame.draw.circle(self.screen, WHITE, (x, y), 4)

    def draw_crosshair(self):
        self.draw_watermark()
        x, y = pygame.mouse.get_pos()
        color = ACCENT
        pygame.draw.circle(self.screen, color, (x, y), 10, 1)
        pygame.draw.line(self.screen, color, (x - 17, y), (x - 5, y), 2)
        pygame.draw.line(self.screen, color, (x + 5, y), (x + 17, y), 2)
        pygame.draw.line(self.screen, color, (x, y - 17), (x, y - 5), 2)
        pygame.draw.line(self.screen, color, (x, y + 5), (x, y + 17), 2)
        pygame.draw.circle(self.screen, WHITE, (x, y), 2)

    def draw_menu(self):
        self.draw_background()
        self.draw_header()
        w, h = self.screen.get_size()
        self.draw_text("Train your flicks.", self.large, WHITE, w // 2, h // 2 - 100, True)
        self.draw_text("A simple aim trainer focused on speed and precision.", self.font, MUTED, w // 2, h // 2 - 42, True)
        button = pygame.Rect(w // 2 - 115, h // 2 + 25, 230, 58)
        pygame.draw.rect(self.screen, ACCENT, button, border_radius=12)
        self.draw_text("START TRAINING", self.font, (12, 24, 23), button.centerx, button.centery, True)
        self.draw_text("60 seconds  •  One target at a time  •  Left click to shoot", self.small, MUTED, w // 2, h // 2 + 120, True)
        self.menu_button = button
        self.draw_crosshair()

    def draw_game(self):
        self.draw_background()
        w, _ = self.screen.get_size()
        self.draw_header()
        remaining = max(0, SESSION_SECONDS - self.elapsed)
        self.draw_stat_card(28, 108, 180, "Time left", f"{remaining:04.1f}s", YELLOW)
        self.draw_stat_card(220, 108, 180, "Score", self.score, ACCENT)
        self.draw_stat_card(412, 108, 180, "Hits", self.hits)
        self.draw_stat_card(604, 108, 180, "Misses", self.misses, RED)
        self.draw_stat_card(796, 108, 180, "Accuracy", f"{self.accuracy():.1f}%")
        self.draw_target()
        self.draw_text("ESC  •  End session", self.small, MUTED, 32, self.screen.get_height() - 27)
        self.draw_crosshair()

    def draw_results(self):
        self.draw_background()
        self.draw_header("SESSION COMPLETE")
        w, h = self.screen.get_size()
        self.draw_text("Nice work.", self.large, WHITE, w // 2, 180, True)
        self.draw_text(f"{self.score}", self.large, ACCENT, w // 2, 270, True)
        self.draw_text("FINAL SCORE", self.small, MUTED, w // 2, 315, True)
        stats = [
            ("HITS", str(self.hits)),
            ("MISSES", str(self.misses)),
            ("ACCURACY", f"{self.accuracy():.1f}%"),
            ("AVG. REACTION", f"{sum(self.reaction_times) / len(self.reaction_times):.0f} ms" if self.reaction_times else "—"),
        ]
        card_w = 190
        gap = 16
        total_w = len(stats) * card_w + (len(stats) - 1) * gap
        start_x = (w - total_w) // 2
        for i, (label, value) in enumerate(stats):
            self.draw_stat_card(start_x + i * (card_w + gap), 365, card_w, label, value)
        button = pygame.Rect(w // 2 - 115, 480, 230, 58)
        pygame.draw.rect(self.screen, ACCENT, button, border_radius=12)
        self.draw_text("PLAY AGAIN", self.font, (12, 24, 23), button.centerx, button.centery, True)
        self.draw_text("Press ENTER to restart  •  ESC to quit", self.small, MUTED, w // 2, 570, True)
        self.results_button = button
        self.draw_crosshair()

    def handle_click(self, pos):
        if self.state == "menu":
            if self.menu_button.collidepoint(pos):
                self.start_game()
            return
        if self.state == "results":
            if self.results_button.collidepoint(pos):
                self.start_game()
            return
        if self.state == "playing":
            self.play_sound("bullet")
            if self.target:
                x, y, spawned_at = self.target
                if math.hypot(pos[0] - x, pos[1] - y) <= TARGET_RADIUS:
                    now = pygame.time.get_ticks()
                    self.hits += 1
                    self.score += 100
                    self.reaction_times.append(now - spawned_at)
                    self.play_sound("hit")
                    self.spawn_target()
                else:
                    self.misses += 1
                    self.play_sound("miss")

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.VIDEORESIZE:
                    self.screen = pygame.display.set_mode(event.size, pygame.RESIZABLE)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.state == "playing":
                            self.finish_game()
                        else:
                            running = False
                    elif event.key == pygame.K_RETURN and self.state in ("menu", "results"):
                        self.start_game()
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_click(event.pos)

            if self.state == "playing":
                self.elapsed = (pygame.time.get_ticks() - self.start_ticks) / 1000.0
                if self.elapsed >= SESSION_SECONDS:
                    self.finish_game()

            if self.state == "menu":
                self.draw_menu()
            elif self.state == "playing":
                self.draw_game()
            else:
                self.draw_results()

            pygame.display.flip()

        pygame.mouse.set_visible(True)
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    AimForge().run()
