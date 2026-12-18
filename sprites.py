import pygame as pg
from pygame.sprite import Sprite
from settings import *
from utils import *
from os import path
from random import randint
from math import *

vec = pg.math.Vector2

# Creates player class with Sprite as super class

def collide_hit_rect(one, two):
    return one.hit_rect.colliderect(two.rect)

# checking for collision with walls and the player.

def collide_with_walls(sprite, group, dir):
    if dir == 'x':
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            # print("collided with wall from x dir")
            if hits[0].rect.centerx > sprite.hit_rect.centerx:
                sprite.pos.x = hits[0].rect.left - sprite.hit_rect.width / 2
            if hits[0].rect.centerx < sprite.hit_rect.centerx:
                sprite.pos.x = hits[0].rect.right + sprite.hit_rect.width / 2
            sprite.vel.x = 0
            sprite.hit_rect.centerx = sprite.pos.x
    if dir == 'y':
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            # print("collided with wall from y dir")
            if hits[0].rect.centery > sprite.hit_rect.centery:
                sprite.pos.y = hits[0].rect.top - sprite.hit_rect.height / 2
            if hits[0].rect.centery < sprite.hit_rect.centery:
                sprite.pos.y = hits[0].rect.bottom + sprite.hit_rect.height / 2
            sprite.vel.y = 0
            sprite.hit_rect.centery = sprite.pos.y
def collide_with_enemies(sprite, group, dir):
    if dir == 'x':
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            # print("collided with wall from x dir")
            if hits[0].rect.centerx > sprite.hit_rect.centerx:
                sprite.pos.x = hits[0].rect.left - sprite.hit_rect.width / 2
            if hits[0].rect.centerx < sprite.hit_rect.centerx:
                sprite.pos.x = hits[0].rect.right + sprite.hit_rect.width / 2
            sprite.vel.x = 0
            sprite.hit_rect.centerx = sprite.pos.x
    if dir == 'y':
        hits = pg.sprite.spritecollide(sprite, group, False, collide_hit_rect)
        if hits:
            # print("collided with wall from y dir")
            if hits[0].rect.centery > sprite.hit_rect.centery:
                sprite.pos.y = hits[0].rect.top - sprite.hit_rect.height / 2
            if hits[0].rect.centery < sprite.hit_rect.centery:
                sprite.pos.y = hits[0].rect.bottom + sprite.hit_rect.height / 2
            sprite.vel.y = 0
            sprite.hit_rect.centery = sprite.pos.y
def collide_with_coins(sprite, group, dir):
    if dir == 'x':
        hits = pg.sprite.spritecollide(sprite, group, True, collide_hit_rect)
        if hits:
            # print("collided with wall from x dir")
            if hits[0].rect.centerx > sprite.hit_rect.centerx:
                sprite.pos.x = hits[0].rect.left - sprite.hit_rect.width / 2
            if hits[0].rect.centerx < sprite.hit_rect.centerx:
                sprite.pos.x = hits[0].rect.right + sprite.hit_rect.width / 2
            sprite.vel.x = 0
            sprite.hit_rect.centerx = sprite.pos.x
    if dir == 'y':
        hits = pg.sprite.spritecollide(sprite, group, True, collide_hit_rect)
        if hits:
            # print("collided with wall from y dir")
            if hits[0].rect.centery > sprite.hit_rect.centery:
                sprite.pos.y = hits[0].rect.top - sprite.hit_rect.height / 2
            if hits[0].rect.centery < sprite.hit_rect.centery:
                sprite.pos.y = hits[0].rect.bottom + sprite.hit_rect.height / 2
            sprite.vel.y = 0
            sprite.hit_rect.centery = sprite.pos.y

# class for the player:
class Player(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites
        Sprite.__init__(self, self.groups)
        self.game = game
        self.spritesheet = Spritesheet(path.join(self.game.img_dir, "sprite_sheet.png"))
        self.load_image()
        self.image = pg.Surface((TILESIZE,TILESIZE))
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        
        # player motion
        self.vel = vec(0,0)
        self.acc = vec(0,0)
        self.pos = vec(x,y) * TILESIZE/2
        self.cofric = PLAYER_FRIC
        self.hit_rect = PLAYER_HIT_RECT
        # stuff with animation
        self.current_frame = 0
        self.last_update = 0
        # states of the player.
        self.moving = False
        self.firing = False
        self.ar = False
        self.coins = self.game.saved_coins
        # cooldowns.
        self.dash_time = 3000
        self.last_dash = 0
        self.fire_time = 250
        self.last_fire = 0
        # Ways to upgrade the player.
        self.speed_mod = 1 + SPEED_INCREASE * (self.game.wave - 1) # makes the player's speed increase every wave
        self.attack_speed = 1
        self.projectile_speed_mod = 1
        self.damage_mod = 1
        # Player stats
        self.health = PLAYER_HEALTH
        self.last_hit = 0
        
        # Mob damage increase
        self.mob_damage_mod = 1 + MOB_DAMAGE_INCREASE * (self.game.wave - 1) # makes the mob's damage increase every wave


    # gets player input
    def get_keys(self):

        keys = pg.key.get_pressed()
        if not self.firing:
            if keys[pg.K_w]:
                self.acc.y = -PLAYER_ACC * self.speed_mod
                if keys[pg.K_q] and self.now - self.last_dash >= self.dash_time:
                    self.vel.y = -DASH_SPEED
            if keys[pg.K_a]:
                self.acc.x = -PLAYER_ACC * self.speed_mod
                if keys[pg.K_q] and self.now - self.last_dash >= self.dash_time:
                    self.vel.x = -DASH_SPEED
            if keys[pg.K_s]:
                self.acc.y = PLAYER_ACC * self.speed_mod
                if keys[pg.K_q] and self.now - self.last_dash >= self.dash_time:
                    self.vel.y = DASH_SPEED
            if keys[pg.K_d]:
                self.acc.x = PLAYER_ACC * self.speed_mod
                if keys[pg.K_q] and self.now - self.last_dash >= self.dash_time:
                    self.vel.x = DASH_SPEED
            if keys[pg.K_q] and self.now - self.last_dash >= self.dash_time:
                self.dash_time = DASH_CD
                self.last_dash = self.now
        if keys[pg.K_f] and self.now - self.last_fire >= self.fire_time * self.attack_speed:
            self.fire()
            self.last_fire = self.now
            self.game.shoot_snd.play()
        if keys[pg.K_f]:
            self.firing = True
        else:
            self.firing = False

    def fire(self):
        mpos = pg.mouse.get_pos()
        targetx = mpos[0]
        targety = mpos[1]
        dx = targetx - self.hit_rect.x
        dy = targety - self.hit_rect.y
        angle = atan2(dx, dy)
        speed_x = PROJECTILE_SPEED * self.projectile_speed_mod * sin(angle)
        speed_y = PROJECTILE_SPEED * self.projectile_speed_mod * cos(angle)
        Bullet(self.game, self.pos.x, self.pos.y, TILESIZE/4, TILESIZE/4, speed_x, speed_y, BULLET_DAMAGE*self.damage_mod)

    def load_image(self):
        self.idle_frames = self.spritesheet.get_image(0,0,TILESIZE, TILESIZE), self.spritesheet.get_image(TILESIZE,0,TILESIZE, TILESIZE)
    def animate(self):
        # use the time element to get the current time
        now = pg.time.get_ticks()
        if not self.moving:
            if now - self.last_update > 350:
                self.last_update = now
                self.current_frame = (self.current_frame + 1) % len(self.idle_frames)
                bottom = self.rect.bottom
                self.image = self.idle_frames[self.current_frame]
                self.rect = self.image.get_rect()
                self.rect.bottom = bottom
        elif self.moving:
            if now - self.last_update > 350:
                self.last_update = now
                self.current_frame = (self.current_frame + 1) % len(self.moving_frames)
                bottom = self.rect.bottom
                self.image = self.moving_frames[self.current_frame]
                self.rect = self.image.get_rect()
                self.rect.bottom = bottom
    # Updates the game every frame to check for collision, animation, inputs, etc.
    def update(self):
        # the gravity doesnt really work
        # gravity or no gravity
        self.acc = vec(0,0)
        #self.acc = vec(0,9.8)
        self.now = pg.time.get_ticks() # getting current time in ticks
        self.get_keys()
        self.acc.x += self.vel.x * self.cofric
        # side scroller fric
        #self.acc.y += self.vel.y
        # top down fric
        self.acc.y += self.vel.y * self.cofric
        self.animate()
        self.vel += self.acc
        max_fall_speed = TILESIZE / max(self.game.dt, 0.001)
        self.vel.y = min(self.vel.y, max_fall_speed)
        if abs(self.vel.x) < 0.1:
            self.vel.x = 0
        if abs(self.vel.y) < 0.1:
            self.vel.y = 0
        self.pos += self.vel * self.game.dt + 0.5 * self.acc * (self.game.dt ** 2)
        hits = pg.sprite.spritecollide(self, self.game.all_coins, True)
        self.now = pg.time.get_ticks()
        # gives the egg-k-47 after collecting enough shells
        if self.ar:
            self.attack_speed *= 0.5
            self.projectile_speed_mod *= 2
            self.damage_mod *= 3
            self.ar = False
        # collects egg shells
        if hits:
            self.coins += 1
            self.game.pickup_snd.play()
            if self.coins > 5:
                self.ar = True
            # print(f"I have {self.coins} coins")
            # spawns a bunch of particles
            for i in range(50):
                Particle(self.game, hits[0].rect.x, hits[0].rect.y)
                hits[0].kill()
        # collisions
        self.hit_rect.centerx = self.pos.x
        collide_with_walls(self, self.game.all_walls, 'x')
        self.hit_rect.centery = self.pos.y
        collide_with_walls(self, self.game.all_walls, 'y')
        self.rect.center = self.hit_rect.center
        self.now = pg.time.get_ticks()
        # gives immunity frames
        if self.now - self.last_hit >= PLAYER_IMMUNITY:
            if pg.sprite.spritecollide(self, self.game.all_mobs, False, collide_hit_rect):
                self.health -= MOB_DAMAGE * self.mob_damage_mod
                self.last_hit = self.now 
                if self.health <= 0:
                    self.game.show_go_screen()
                    self.game.wave = 1
                    self.health = PLAYER_HEALTH
                    self.coins = 0
                    self.game.saved_coins = 0
                    self.game.wave_complete = True
        if self.rect.left >= WIDTH:
            self.pos = vec(WIDTH/2,((HEIGHT/2)+TILESIZE))
        if self.rect.right <= 0:
            self.pos = vec(WIDTH/2,((HEIGHT/2)+TILESIZE))
        if self.rect.top >= HEIGHT:
            self.pos = vec(WIDTH/2,((HEIGHT/2)+TILESIZE))
        if self.rect.bottom <= 0:
            self.pos = vec(WIDTH/2,((HEIGHT/2)+TILESIZE))


# class for the enemy/evil sponge bob:
class Mob(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_mobs
        Sprite.__init__(self, self.groups)
        self.game = game
        self.spritesheet = Spritesheet(path.join(self.game.img_dir, "sprite_sheet.png"))
        self.image = self.spritesheet.get_image(64,0,TILESIZE, TILESIZE)
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 100
        self.vel = vec(0,0)
        self.pos = vec(x,y) * TILESIZE
        # used Claude to fix this problem because I didnt know the best way to fix the problem I found (.copy())
        self.hit_rect = MOB_HIT_RECT.copy()
        self.hit_rect.center = self.pos
        self.current_frame = 0
        self.last_update = 0
        self.moving = False
        # Mob stats:
        self.health_multiplier = 1 + MOB_HEALTH_INCREASE * (self.game.wave - 1) # makes the mob's health increase every wave
        self.speed_multiplier = 1 + MOB_SPEED_INCREASE * (self.game.wave - 1) # makes the mob's speed increase every wave
        self.health = 15 * self.health_multiplier
        self.last_hit = 0
        # Current time
        self.now = pg.time.get_ticks()
        print("player instance created")
        self.load_images()


    def load_images(self):
            self.idle_frames = [self.spritesheet.get_image(64,0, TILESIZE,TILESIZE), self.spritesheet.get_image(96,0, TILESIZE,TILESIZE)]
    def animate(self):
            now = pg.time.get_ticks()
            if not self.moving:
                # this determines when to display the next frame
                if now - self.last_update > 350:
                    self.last_update = now
                    self.current_frame = (self.current_frame + 1) % len(self.idle_frames)
                    bottom = self.rect.bottom
                    self.image = self.idle_frames[self.current_frame]
                    self.rect = self.image.get_rect()
                    self.rect.bottom = bottom
            elif self.moving:
                if now - self.last_update > 350:
                    self.last_update = now
                    self.current_frame = (self.current_frame + 1) % len(self.moving_frames)
                    bottom = self.rect.bottom
                    self.image = self.moving_frames[self.current_frame]
                    self.rect = self.image.get_rect()
                    self.rect.bottom = bottom
    
    def follow(self, obj):
        # make the player follow the given object
        direction = vec(obj.rect.centerx - self.rect.centerx, obj.rect.centery - self.rect.centery)
        if direction.length() > 0:
            direction = direction.normalize() * MOB_SPEED * self.speed_multiplier
        self.vel = direction
# takes damage from the player/bullet
    def take_damage(self, damage):
        self.health -= damage
        self.last_hit = pg.time.get_ticks()
        if self.health <= 0:
            self.kill()

    def update(self):
        self.animate()
        self.follow(self.game.player)
        self.pos += self.vel * self.speed * self.game.dt
        self.hit_rect.centerx = self.pos.x
        collide_with_walls(self, self.game.all_walls, 'x')
        self.hit_rect.centery = self.pos.y
        collide_with_walls(self, self.game.all_walls, 'y')
        self.rect.center = self.hit_rect.center
        self.hit_rect.centerx = self.pos.x
        # collide_with_enemies(self, self.game.all_mobs, 'x')
        # self.hit_rect.centery = self.pos.y
        # collide_with_enemies(self, self.game.all_mobs, 'y')
        # self.rect.center = self.hit_rect.center
        self.now = pg.time.get_ticks()
        hits = pg.sprite.spritecollide(self, self.game.all_bullets, False)

        
class Bullet(Sprite):
    def __init__(self, game, x, y, w, h, sx, sy, damage):
        self.groups = game.all_sprites, game.all_bullets
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((w,h))
        self.image.set_colorkey(BLACK)
        self.rect = self.image.get_rect()
        self.radius = TILESIZE/8
        pg.draw.circle(self.image, YELLOW, self.rect.center, self.radius)
        self.rect.x = x
        self.rect.y = y
        self.speed_x = sx
        self.speed_y = sy
        # bullet stats
        self.damage = damage
        # Used AI to find out how to make the pierccing work more effectively
        self.max_pierce = 2
        self.hit_mobs = set()

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        for mob in pg.sprite.spritecollide(self,self.game.all_mobs, False):
            if mob not in self.hit_mobs:
                self.hit_mobs.add(mob)
                mob.take_damage(self.damage)
            if len(self.hit_mobs) >= self.max_pierce or pg.sprite.spritecollideany(self,self.game.all_walls) or not self.game.screen.get_rect().colliderect(self.rect):
                self.kill()


class Particle(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_particles
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE/4,TILESIZE/4))
        self.image.fill(GRAY)
        self.rect = self.image.get_rect()
        self.vel = vec(randint(-180, 180),randint(-180, 180))
        self.pos = vec(x,y)
        self.speed = 5
        self.rect.center = self.pos
        self.countdown = Cooldown()
        self.countdown.event_time = floor(pg.time.get_ticks()/1000)

    def update(self):
        self.countdown.ticking()
        self.pos += self.vel * self.speed * self.game.dt
        if self.countdown.delta > 1:
            self.kill()
            # print(str(len(self.game.all_particles)))
        self.rect.x = self.pos.x
        self.rect.y = self.pos.y

# Making a green wall sprite.
class Wall(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_walls
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE,TILESIZE))
        self.image.fill(DARK_GRAY)
        self.rect = self.image.get_rect()
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE
        self.x = x * TILESIZE
        self.y = y * TILESIZE

# creates a coin
class Coin(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_coins
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE, TILESIZE))
        pg.draw.circle(self.image, GRAY, (TILESIZE/2, TILESIZE/2), TILESIZE/2)
        # pg.draw.ellipse(self.image, GOLD, (TILESIZE/2, TILESIZE/2), TILESIZE/2)
        self.image.set_colorkey(BLACK)
        # self.image.fill(GOLD)
        self.rect = self.image.get_rect()
        self.vel = vec(0,0) 
        self.pos = vec(x,y) * TILESIZE
        self.rect.center = self.pos

class FloorTile(Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.all_tiles
        Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pg.Surface((TILESIZE,TILESIZE))
        self.image.fill(CYAN)
        self.rect = self.image.get_rect()
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE
        self.x = x * TILESIZE
        self.y = y * TILESIZE


