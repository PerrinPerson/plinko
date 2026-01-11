import pygame
from pygame import Vector2
import math

from ball import Ball
from pin import Pin
import misc

pygame.init()

screen = pygame.display.set_mode((misc.SCREEN_WIDTH, misc.SCREEN_HEIGHT))
clock = pygame.time.Clock()

running = True

dt = 0

pins: list[Pin] = list()
balls: list[Ball] = list()
for i in range(misc.NUM_BALLS):
    balls.append(Ball(20, "0xffffff", pygame.Vector2(misc.SCREEN_WIDTH / 2 - misc.NUM_BALLS / 2 * 50 + i * 50, 0)))

num_pins_x = 11
num_pins_y = 5

x_margin = 50
y_margin = 50
for y in range(num_pins_y):
    pin_y = y_margin + y * ((misc.SCREEN_HEIGHT - y_margin * 2) / (num_pins_y - 1))
    x_margin += 20
    for x in range(num_pins_x):
        pin_x = x_margin + x * ((misc.SCREEN_WIDTH - x_margin * 2) / (num_pins_x - 1))
        pins.append(Pin(Vector2(pin_x, pin_y)))
    num_pins_x -= 1

while running:
    # poll for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for ball in balls:
        if ball.update(dt, pins) and ball.can_split():
            # update returns True if a collision occurred
            # could do something here to signal that that happened...?
            ball.split(balls)

    for pin in pins:
        pin.update(dt)

    screen.fill("0x0099FF")

    for ball in balls:
        ball.draw(screen)

    for pin in pins:
        pin.draw(screen)

    pygame.display.flip()

    dt = clock.tick(60) / 1000

pygame.quit()
