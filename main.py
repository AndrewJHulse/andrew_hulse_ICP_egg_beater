# This file was created by: Chris Cozort
# Content inspired by: Chris Bradfield.
# I do solemnly swear to create concise and informative comments.

'''
The game engine consists of three (4) basic components
Input - keys, buttons, voice, mouse, touch, breath, movement, joysick
Process - input processed (direction of control, magnitude)
Output - Draw new frames, pixels, sound, haptics (senses)

GOALS: Beat a bunch of bosses in a row
RULES: Don't die by the bosses can't leave the map
FEEDBACK: pressing q makes the character dash, using wasd for movement, 
FREEDOM: 
'''

import pygame as pg
from os import path
from settings import *
from sprites import *
from utils import *


# the game class a blueprint for the whole game
class Game:
    # game class iniatiating
    def __init__(self):
        pg.init()
        pg.mixer.init()
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        print('game class initialized')
        self.clock = pg.time.Clock()
        self.wave = 1
        self.wave_complete = False
        self.running = True
        self.playing = True
        self.score = 0
        self.highscore = 0
        if self.wave > 1:
            self.saved_coins = self.player.coins
        else:
            self.saved_coins = 0
        if self.saved_coins > 5:
            self.ar = True
        else:
            self.ar = False

    def load_data(self, map):
        self.game_dir = path.dirname(__file__)
        self.game_save_file = path.join(self.game_dir, "highscore.txt")
        self.img_dir = path.join(self.game_dir, 'images')
        # sound stuff
        self.snd_dir = path.join(self.game_dir, 'sounds')
        self.pickup_snd = pg.mixer.Sound(path.join(self.snd_dir, "coin_pickup.wav"))
        self.music_snd = pg.mixer.Sound(path.join(self.snd_dir, "background_music.mp3"))

        self.map = Map(path.join(self.game_dir, map))

        # file creation
        try:
            with open(self.game_save_file, 'x', encoding="utf-8") as file:
                file.write("Hello, World!")
            print("File created successfully.")
        except FileExistsError:
            print("File already exists. No action taken.")

        # opens the file and sets the highscore to 0
        with open(self.game_save_file, 'r') as f:
            try:
                self.highscore = int(f.read())
                print('high score set')
            except:
                self.highscore = 0
                print("high score is zero")
# all sprites being instantiated
    def new(self):
        # whenever new is ran, another wave starts with a new map and more enemies.
        self.wave_complete = False
        # all the Class sprite groups
        if self.wave == 5:
            self.load_data('level6.txt')
        else:
            random_map = randint(1, 5)
            self.load_data('level'+str(random_map)+'.txt')
        self.all_sprites = pg.sprite.Group()
        self.all_walls = pg.sprite.Group()
        self.all_mobs = pg.sprite.Group()
        self.all_coins = pg.sprite.Group()
        self.all_particles = pg.sprite.Group()
        self.all_tiles = pg.sprite.Group()
        self.all_bullets = pg.sprite.Group()

# all stuff on the map made
        for row, tiles in enumerate(self.map.data):
            for col, tile in enumerate(tiles):
                if tile == '1':
                    Wall(self, col, row)
                if tile == 'M':
                    Mob(self, col, row)
                if tile == 'G':
                    Coin(self, col, row)
        for row, tiles in enumerate(self.map.data):
            for col, tile in enumerate(tiles):
                if tile == 'P':
                    self.player = Player(self, col, row)
        pg.mixer.music.load(path.join(self.snd_dir, "background_music.mp3"))
        pg.mixer.music.play(loops=-1)
        self.player.coins = self.saved_coins

    def run(self):
        # allows looping of the game to create waves of enemies and new maps.
        while self.running and not self.wave_complete:
            # sets the delta time property and runs the tick function at FPS/1000
            self.dt = self.clock.tick(FPS) / 1000
            self.events() # this gets player input
            self.update() # this updates the game
            self.draw() # this draws sprites
    
    def events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                if self.score > self.highscore:
                    with open(path.join(self.game_dir, self.game_save_file), 'w') as f:
                        f.write(str(self.score))
                if self.playing:
                    self.playing = False
                self.running = False
    # this helps change the game based on inputs
    def update(self):
        self.all_sprites.update()
        # if all the enemies are killed you go to the next stage
        if len(self.all_mobs) == 0 and self.player.coins == self.wave:
            self.wave += 1
            self.wave_complete = True
            self.saved_coins = self.player.coins

    # draw text on screen anywhere 
    def draw_text(self, text, size, color, x, y):
        font_name = pg.font.match_font('arial')
        # instantiate the Font class
        font = pg.font.Font(font_name, size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x,y)
        self.screen.blit(text_surface, text_rect)


    def draw(self):
        self.screen.fill(LIGHT_GRAY)
        self.all_sprites.draw(self.screen)
        self.draw_text("Frames per second: " + str(floor(1/self.dt) ), 24, BLACK, 110, 0)
        self.draw_text(f"Wave:{self.wave} ", 24, BLACK, WIDTH-100, 0)
        self.draw_text(f"Egg Shells:{self.player.coins}/6 ", 24, BLACK, WIDTH-300, 0)
        # self.draw_text(f"High score:{self.highscore} ", 24, WHITE, WIDTH/2, HEIGHT/11)
        pg.display.flip()
    def game_over(self):
        # lose the game
        self.wave = 1
        self.saved_coins = 0
        self.wave_complete
    # used ai to help me make a health bar but like it doesn't really work.
    def health_bar(self, x, y, w, h, pct, color):
        pct = max(0, min(pct, 1))
        pg.draw.rect(self.screen, DARK_GRAY, (x, y, w, h))
        pg.draw.rect(self.screen, color, (x, y, w * pct, h))
        pg.draw.rect(self.screen, BLACK, (x, y, w, h), 2)

if __name__ == "__main__":
    g = Game()

while g.running:
    g.new()
    g.run()

pg.quit()