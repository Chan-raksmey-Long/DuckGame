import random
from pathlib import Path
from sys import exit

import pygame


WIDTH, HEIGHT = 900, 450
GROUND_Y = 380
FPS = 60
LEVEL_COUNT = 10
POINTS_PER_LEVEL = 100
SKY_COLOR = (142, 210, 244)

ASSET_DIR = Path(__file__).parent / "image"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
AUDIO_EXTENSIONS = {".mp3", ".ogg", ".wav", ".flac", ".mid", ".midi"}
DUCK_SIZE = (78, 82)
GRAVITY = 0.95
JUMP_SPEED = -18
DUCK_FRAME_MS = 120


def find_asset(default_name, keywords): # Find asset file based on default name and keywords, prioritizing exact matches and most recent files
    default_path = ASSET_DIR / default_name
    if default_path.exists():
        return default_path

    images = [
        path
        for path in ASSET_DIR.iterdir()
        if path.suffix.lower() in IMAGE_EXTENSIONS and not path.stem.lower().startswith("level")
    ]
    matches = [path for path in images if any(keyword in path.stem.lower() for keyword in keywords)]

    if matches:
        return max(matches, key=lambda path: path.stat().st_mtime)

    if images:
        return max(images, key=lambda path: path.stat().st_mtime)

    raise FileNotFoundError(f"No image files found in {ASSET_DIR}")


def find_level_assets():
    level_images = []

    for number in range(1, 10):
        matches = [
            path
            for path in ASSET_DIR.iterdir()
            if path.suffix.lower() in IMAGE_EXTENSIONS and path.stem.lower() == f"level{number}"
        ]

        if matches:
            level_images.append(matches[0])

    return level_images


def find_optional_asset(keywords):
    if not ASSET_DIR.exists():
        return None

    images = [path for path in ASSET_DIR.iterdir() if path.suffix.lower() in IMAGE_EXTENSIONS]
    matches = [
        path
        for path in images
        if any(keyword in path.stem.lower() for keyword in keywords)
    ]

    if matches:
        return max(matches, key=lambda path: path.stat().st_mtime)

    return None


def find_optional_audio(default_name, keywords):
    default_path = ASSET_DIR / default_name
    if default_path.exists():
        return default_path

    if not ASSET_DIR.exists():
        return None

    # Search for audio files matching keywords, prioritizing most recent files
    audio_files = [path for path in ASSET_DIR.iterdir() if path.suffix.lower() in AUDIO_EXTENSIONS]
    matches = [
        path
        for path in audio_files
        if any(keyword in path.stem.lower() for keyword in keywords)
    ]

    if matches:
        return max(matches, key=lambda path: path.stat().st_mtime)

    return None


def find_walk_assets():
    walk_images = []

    for number in range(1, 5):
        matches = [
            path
            for path in ASSET_DIR.iterdir()
            if path.suffix.lower() in IMAGE_EXTENSIONS and path.stem.lower() == f"walk{number}"
        ]

        if matches:
            walk_images.append(matches[0])

    return walk_images


def play_music(music_path):
    if not music_path or not pygame.mixer.get_init():
        return

    try:
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.set_volume(0.45)
        pygame.mixer.music.play(-1)
    except pygame.error:
        return

# Load image with optional resizing and alpha conversion
def load_image(path, size=None, alpha=True):
    image = pygame.image.load(path)
    image = image.convert_alpha() if alpha else image.convert()
    if size:
        image = pygame.transform.smoothscale(image, size)
    return image


def load_optional_image(path, size=None, fallback=None):
    if path.exists():
        return load_image(path, size)

    return fallback


def make_duck_frames(base_image): 
    lifted = pygame.transform.smoothscale(base_image, (DUCK_SIZE[0], DUCK_SIZE[1] - 4))
    frame = pygame.Surface(DUCK_SIZE, pygame.SRCALPHA)
    frame.blit(lifted, (0, 4))
    return [base_image, frame]


def load_duck_frames(player_path):
    walk_paths = find_walk_assets()

    if walk_paths:
        return [load_image(path, DUCK_SIZE) for path in walk_paths]

    return make_duck_frames(load_image(player_path, DUCK_SIZE))


def make_icon_button(kind, active=True):
    surface = pygame.Surface((54, 54), pygame.SRCALPHA)
    bg_color = (255, 255, 255, 210)
    line_color = (33, 34, 39)
    pygame.draw.circle(surface, bg_color, (27, 27), 25)
    pygame.draw.circle(surface, line_color, (27, 27), 25, 3)

    if kind == "sound":
        pygame.draw.polygon(surface, line_color, ((15, 23), (23, 23), (34, 14), (34, 40), (23, 31), (15, 31)))
        pygame.draw.arc(surface, line_color, pygame.Rect(31, 18, 14, 18), -0.7, 0.7, 3)
        pygame.draw.arc(surface, line_color, pygame.Rect(34, 13, 20, 28), -0.7, 0.7, 3)
        if not active:
            pygame.draw.line(surface, (210, 52, 52), (14, 14), (40, 40), 5)
    elif kind == "setting":
        pygame.draw.circle(surface, line_color, (27, 27), 6)
        for angle in range(0, 360, 45):
            direction = pygame.Vector2(1, 0).rotate(angle)
            start = pygame.Vector2(27, 27) + direction * 13
            end = pygame.Vector2(27, 27) + direction * 20
            pygame.draw.line(surface, line_color, start, end, 5)

    return surface


def draw_settings_panel(screen, font): # Draw a simple settings panel with instructions for controls
    panel = pygame.Rect(WIDTH - 292, 84, 248, 122)
    pygame.draw.rect(screen, (255, 255, 255, 225), panel, border_radius=8)
    pygame.draw.rect(screen, (33, 34, 39), panel, 2, border_radius=8)
    draw_text(screen, font, "Click: Jump", (33, 34, 39), (panel.x + 18, panel.y + 18))
    draw_text(screen, font, "Click Play: Start", (33, 34, 39), (panel.x + 18, panel.y + 50))
    draw_text(screen, font, "R: Restart", (33, 34, 39), (panel.x + 18, panel.y + 82))


def make_cactus(width, height): # Create a simple cactus shape using rectangles, with arms appearing at certain height thresholds
    surface = pygame.Surface((width + 18, height), pygame.SRCALPHA)
    green = (38, 126, 91)
    dark_green = (22, 92, 70)

    main_stem = pygame.Rect(width // 2 - 8, 0, 16, height)
    pygame.draw.rect(surface, green, main_stem, border_radius=4)
    pygame.draw.rect(surface, dark_green, main_stem, 3, border_radius=4)

    if height > 42:
        left_arm = pygame.Rect(3, height // 3, 18, 12)
        left_up = pygame.Rect(3, height // 3 - 18, 11, 28)
        pygame.draw.rect(surface, green, left_arm, border_radius=4)
        pygame.draw.rect(surface, green, left_up, border_radius=4)
        pygame.draw.rect(surface, dark_green, left_arm, 2, border_radius=4)
        pygame.draw.rect(surface, dark_green, left_up, 2, border_radius=4)

    if height > 55:
        right_arm = pygame.Rect(width // 2 + 7, height // 2, 24, 12)
        right_up = pygame.Rect(width + 4, height // 2 - 20, 11, 32)
        pygame.draw.rect(surface, green, right_arm, border_radius=4)
        pygame.draw.rect(surface, green, right_up, border_radius=4)
        pygame.draw.rect(surface, dark_green, right_arm, 2, border_radius=4)
        pygame.draw.rect(surface, dark_green, right_up, 2, border_radius=4)

    return surface


class Player:
    def __init__(self, images): # Initialize player with animation frames, position, velocity, and state
        self.images = images
        self.frame_index = 0
        self.animation_timer = 0
        self.rect = self.images[0].get_rect(midbottom=(120, GROUND_Y + 6))
        self.velocity_y = 0
        self.on_ground = True

    def jump(self): # Make the player jump by setting vertical velocity if on the ground, and update state to indicate player is in the air
        if self.on_ground:
            self.velocity_y = JUMP_SPEED
            self.on_ground = False

    def update(self, dt): # Update player's vertical position based on velocity and gravity, and handle landing on the ground with animation changes
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

        if self.rect.bottom >= GROUND_Y + 6:
            self.rect.bottom = GROUND_Y + 6
            self.velocity_y = 0
            self.on_ground = True
            self.animation_timer += dt
            if self.animation_timer >= DUCK_FRAME_MS:
                self.animation_timer = 0
                self.frame_index = (self.frame_index + 1) % len(self.images)

    def draw(self, screen): # Draw the player on the screen with appropriate rotation based on their state
        tilt = -7 if not self.on_ground and self.velocity_y < 0 else 4 if not self.on_ground else 0
        image = pygame.transform.rotate(self.images[self.frame_index], tilt)
        rect = image.get_rect(center=self.rect.center)
        screen.blit(image, rect)

    @property
    def hitbox(self): # Return a smaller rectangle for collision detection to make the game feel more fair, by reducing the size of the hitbox compared to the actual sprite
        return self.rect.inflate(-26, -18)


class Obstacle:
    def __init__(self, speed, level, obstacle_images):
        if obstacle_images:
            index = min(len(obstacle_images) - 1, (level - 1) % 7)
            image = obstacle_images[index]
            size = 56 + min(34, level * 4)
            self.image = pygame.transform.smoothscale(image, (size, size))
        else:
            height_bonus = min(18, level * 2)
            width = random.choice((28, 34, 42))
            height = random.choice((48, 58, 70)) + height_bonus
            self.image = make_cactus(width, height)

        self.rect = self.image.get_rect(midbottom=(WIDTH + 60, GROUND_Y + 4))
        self.speed = speed

    def update(self, speed):
        self.speed = speed
        self.rect.x -= self.speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    @property
    def hitbox(self):
        return self.rect.inflate(-10, -8)


def draw_text(screen, font, text, color, pos, center=False): # Render text on the screen at a given position, with an option to center it
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=pos) if center else surface.get_rect(topleft=pos)
    screen.blit(surface, rect)


def draw_progress(screen, level, score): # Draw a progress bar indicating how close the player is to reaching the next level, based on their current score and the points required for each level
    level_start = (level - 1) * POINTS_PER_LEVEL
    level_points = max(0, score - level_start)
    progress = min(1, level_points / POINTS_PER_LEVEL)

    outer = pygame.Rect(WIDTH - 270, 58, 230, 16)
    inner = pygame.Rect(outer.x + 3, outer.y + 3, int((outer.width - 6) * progress), outer.height - 6)
    pygame.draw.rect(screen, (236, 236, 232), outer, border_radius=8)
    pygame.draw.rect(screen, (38, 126, 91), inner, border_radius=5)
    pygame.draw.rect(screen, (33, 34, 39), outer, 2, border_radius=8)


def reset_game(player_images): # Reset the game state to start a new game, initializing the player, obstacles, score, level, speed, timers, and flags for active and won states
    return {
        "player": Player(player_images),
        "obstacles": [],
        "score": 0,
        "level": 1,
        "speed": 7,
        "spawn_timer": 0,
        "ground_scroll": 0.5,
        "sky_scroll": 0,
        "active": True,
        "won": False,
    }


def main():
    # កំណត់ប្រព័ន្ធសំឡេងមុនពេលចាប់ផ្តើម Pygame
    pygame.mixer.pre_init(44100, -16, 2, 512)
    pygame.init() # start all game
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Duck Dino Runner")
    clock = pygame.time.Clock()

    # ប្រើសម្រាប់សរសេរអក្សរនៅក្នុង Game
    title_font = pygame.font.Font(None, 58)
    ui_font = pygame.font.Font(None, 34)
    small_font = pygame.font.Font(None, 26)

    # Path គឺជាទីតាំង File
    ground_path = find_asset("ground.png", ("ground", "floor", "road", "land"))
    player_path = find_asset("duck.png", ("duck", "dino", "player", "character"))
    intro_path = ASSET_DIR / "GameIntro.png"
    play_button_path = ASSET_DIR / "button play.png"
    exit_button_path = ASSET_DIR / "button Exit.png"
    start_button_path = ASSET_DIR / "start button.png"
    end_button_path = ASSET_DIR / "End button.png"
    settings_icon_path = ASSET_DIR / "setting.png"
    sound_on_icon_path = ASSET_DIR / "sound on.png"
    sound_off_icon_path = ASSET_DIR / "sound off.png"
    music_path = find_optional_audio("sound.mp3", ("sound", "music", "bgm", "song"))
    cloud1_path = ASSET_DIR / "cloud1.png"
    cloud2_path = ASSET_DIR / "cloud2.png"

    intro_image = load_image(intro_path, (WIDTH, HEIGHT))
    play_button = load_image(play_button_path, (190, 78))
    play_button_rect = play_button.get_rect(center=(WIDTH // 2, HEIGHT - 88))
    exit_button = load_optional_image(exit_button_path, (190, 78), make_icon_button("setting"))
    exit_rect = exit_button.get_rect(midtop=(WIDTH // 2, play_button_rect.bottom + 12))
    settings_icon = load_optional_image(settings_icon_path, (50, 50), make_icon_button("setting"))
    sound_on_icon = load_optional_image(sound_on_icon_path, (54, 54), make_icon_button("sound", True))
    sound_off_icon = load_optional_image(sound_off_icon_path, (54, 54), make_icon_button("sound", False))
    settings_rect = settings_icon.get_rect(topright=(WIDTH - 28, 24))
    sound_rect = pygame.Rect(settings_rect.x - 66, settings_rect.y, 54, 54)
    ground = load_image(ground_path, (WIDTH, 112))
    player_images = load_duck_frames(player_path)
    cloud1 = load_image(cloud1_path, (887, 351))
    cloud2 = load_image(cloud2_path, (763, 679))
    obstacle_images = [load_image(path) for path in find_level_assets()]
    game_over_path = find_optional_asset(("gameover", "game_over", "game-over", "lost", "lose"))
    game_over_image = load_image(game_over_path, (330, 165)) if game_over_path else None
    
    # Load Game Over Buttons
    start_button_gameover = load_image(start_button_path, (120, 60))
    end_button_gameover = load_image(end_button_path, (120, 60))

    game = reset_game(player_images)
    high_score = 0
    started = False
    sound_on = True
    show_settings = False
    intro_anim_progress = 0
    intro_anim_duration = 1000
    play_music(music_path) # Path for sound

    while True:
        # កំណត់ FPS
        dt = clock.tick(FPS)

        # ទទួល Event ដូចជា Keyboard and Mouse
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # close game
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN: # keyboard event
                if not started and event.key in (pygame.K_SPACE, pygame.K_RETURN): # start game with space or enter
                    started = True
                    game = reset_game(player_images)
                    continue

                if event.key == pygame.K_SPACE: # jump with space
                    if game["active"]:
                        game["player"].jump()
                    else:
                        game = reset_game(player_images)

                if event.key == pygame.K_r and not game["active"]: # restart game with R
                    game = reset_game(player_images)

            if event.type == pygame.MOUSEBUTTONDOWN: # mouse click event
                if not started: # Check for button clicks in intro screen
                    if play_button_rect.collidepoint(event.pos): # start game with play button
                        started = True
                        game = reset_game(player_images)
                    elif exit_rect.collidepoint(event.pos): # exit game with exit button
                        pygame.quit()
                        exit()
                    elif sound_rect.collidepoint(event.pos): # toggle sound with sound button
                        sound_on = not sound_on
                        if pygame.mixer.get_init(): # Check if mixer is initialized before trying to play/pause music
                            if sound_on:
                                pygame.mixer.music.unpause()
                                if not pygame.mixer.music.get_busy():
                                    play_music(music_path)
                            else: # If sound is turned off, pause the music
                                pygame.mixer.music.pause() 
                    elif settings_rect.collidepoint(event.pos): # toggle settings with settings button
                        show_settings = not show_settings
                elif game["active"]:
                    game["player"].jump()
                else:
                    # Game Over - Check for button clicks
                    start_button_rect = start_button_gameover.get_rect(center=(WIDTH // 2 - 120, 290))
                    end_button_rect = end_button_gameover.get_rect(center=(WIDTH // 2 + 120, 290))
                    
                    if start_button_rect.collidepoint(event.pos):
                        game = reset_game(player_images)
                    elif end_button_rect.collidepoint(event.pos):
                        pygame.quit()
                        exit()
                    else:
                        game = reset_game(player_images)

        if not started: # Show Animate intro screen 
            intro_anim_progress = min(intro_anim_duration, intro_anim_progress + dt) # Animate play button sliding up and exit button following it
            progress = intro_anim_progress / intro_anim_duration # calculate progress for average animation
            ease = 1 - (1 - progress) ** 3 # ease out cubic function for smooth animation
            start_y = HEIGHT + play_button_rect.height
            target_y = HEIGHT - 150
            current_y = start_y + (target_y - start_y) * ease 
            play_button_rect.center = (WIDTH // 2, int(current_y))
            exit_rect.midtop = (WIDTH // 2, play_button_rect.bottom + 12)

        if started and game["active"]: # Update game state
            game["score"] += dt / 100
            game["level"] = min(LEVEL_COUNT, int(game["score"] // POINTS_PER_LEVEL) + 1) # calculate level based on score 
            game["speed"] = 6 + game["level"] # update game speed based on level
            game["spawn_timer"] -= dt

            if game["score"] >= LEVEL_COUNT * POINTS_PER_LEVEL: # check if player has won the game
                game["active"] = False
                game["won"] = True
                high_score = max(high_score, int(game["score"]))

            if game["spawn_timer"] <= 0: # spawn new obstacle based on level and speed
                game["obstacles"].append(Obstacle(game["speed"], game["level"], obstacle_images))
                gap = random.randint(900, 1280) - (game["level"] * 55)
                game["spawn_timer"] = max(440, gap) # set minimum spawn timer to 440ms

            game["player"].update(dt)

            for obstacle in game["obstacles"]: # update each obstacle's position based on game speed
                obstacle.update(game["speed"])

            game["obstacles"] = [obstacle for obstacle in game["obstacles"] if obstacle.rect.right > -20]

            if any(game["player"].hitbox.colliderect(obstacle.hitbox) for obstacle in game["obstacles"]): # check for collision between player and obstacles
                game["active"] = False
                high_score = max(high_score, int(game["score"]))

            game["ground_scroll"] = (game["ground_scroll"] - game["speed"]) % WIDTH
            game["sky_scroll"] = (game["sky_scroll"] - max(1, game["speed"] // 2)) % WIDTH

        if not started: # Show intro screen with buttons and settings
            screen.blit(intro_image, (0, 0))
            screen.blit(play_button, play_button_rect)
            screen.blit(exit_button, exit_rect)
            screen.blit(sound_on_icon if sound_on else sound_off_icon, sound_rect)
            screen.blit(settings_icon, settings_rect)
            if show_settings:
                draw_settings_panel(screen, small_font)
            pygame.display.update()
            continue

        screen.fill(SKY_COLOR) # Fill background with sky color
        cloud_scroll = game["sky_scroll"]
        screen.blit(cloud1, (-cloud_scroll, 60))
        screen.blit(cloud1, (WIDTH - cloud_scroll, 60))
        screen.blit(cloud2, ((WIDTH // 2) - cloud_scroll, 100))
        screen.blit(cloud2, ((WIDTH + WIDTH // 2) - cloud_scroll, 100))
        screen.blit(ground, (-game["ground_scroll"], GROUND_Y - 5))
        screen.blit(ground, (WIDTH - game["ground_scroll"], GROUND_Y - 5))

        for obstacle in game["obstacles"]: # Draw each obstacle on the screen
            obstacle.draw(screen)

        game["player"].draw(screen)

        # Draw UI elements like score, level, high score, and progress bar
        pygame.draw.line(screen, (77, 74, 67), (0, GROUND_Y + 3), (WIDTH, GROUND_Y + 3), 3)
        draw_text(screen, ui_font, f"Score: {int(game['score'])}", (33, 34, 39), (24, 18))
        draw_text(screen, ui_font, f"Level: {game['level']}/{LEVEL_COUNT}", (33, 34, 39), (24, 52))
        draw_text(screen, ui_font, f"HI: {high_score}", (33, 34, 39), (WIDTH - 140, 18))
        draw_progress(screen, game["level"], game["score"])

        if int(game["score"]) < 2 and game["active"]:
            draw_text(screen, small_font, "Click to jump", (33, 34, 39), (WIDTH // 2, 62), center=True)

        if not game["active"]: # Show Game Over or Win screen with score and buttons
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((255, 255, 255, 150))
            screen.blit(overlay, (0, 0))

            if game["won"]:
                draw_text(screen, title_font, "You Beat Level 10!", (33, 34, 39), (WIDTH // 2, 150), center=True)
            elif game_over_image:
                image_rect = game_over_image.get_rect(center=(WIDTH // 2, 145))
                screen.blit(game_over_image, image_rect)
            else:
                draw_text(screen, title_font, "Game Over", (33, 34, 39), (WIDTH // 2, 150), center=True)

            draw_text(
                screen,
                ui_font,
                f"Score {int(game['score'])}   High Score {high_score}",
                (33, 34, 39),
                (WIDTH // 2, 205),
                center=True,
            )
            
            # Draw Game Over Buttons
            start_button_rect = start_button_gameover.get_rect(center=(WIDTH // 2 - 90, 270))
            end_button_rect = end_button_gameover.get_rect(center=(WIDTH // 2 + 90, 270))
            
            screen.blit(start_button_gameover, start_button_rect) # show start button
            screen.blit(end_button_gameover, end_button_rect) # show end button

        pygame.display.update()


if __name__ == "__main__":
    main()
