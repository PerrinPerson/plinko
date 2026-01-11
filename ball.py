import pygame
import math

import misc
from pin import Pin


class Ball:
    radius: int = 20
    pos: pygame.Vector2 = pygame.Vector2(0, 0)
    vel: pygame.Vector2 = pygame.Vector2(5, 0)  # in pixels per second
    color: "0x000000"

    def __init__(self, radius, color, pos):
        self.radius = radius
        self.color = color
        self.pos = pos
        self.split_count = 0
        self.max_split_count = 0

    def update(self, dt, pins: list[Pin]):
        self.vel = self.vel + misc.GRAVITY

        did_collide = False

        # check collision with each pin
        for pin in pins:
            did_collide = did_collide or self.do_collide(pin, dt)

        self.pos = self.pos + self.vel * dt

        # wrap the ball position when it reaches the edge of the screen
        if self.pos.y < -self.radius:
            self.pos.y = misc.SCREEN_HEIGHT + self.radius
        if self.pos.y > misc.SCREEN_HEIGHT + self.radius:
            self.pos.y = -self.radius
        if self.pos.x < -self.radius:
            self.pos.x = misc.SCREEN_WIDTH + self.radius
        if self.pos.x > misc.SCREEN_WIDTH + self.radius:
            self.pos.x = -self.radius

        return did_collide

    def draw(self, surface: pygame.Surface):
        pygame.draw.circle(surface, self.color, self.pos, self.radius)

    def do_collide(self, pin: Pin, dt):
        point = pin.pos
        line_start = self.pos
        line_end = self.pos + self.vel * dt

        sum_radii = self.radius + pin.radius
        sum_radii_square = sum_radii * sum_radii

        closest_point = misc.closest_point_on_line(point, line_start, line_end)

        dist_squared_pin_to_closest_point = closest_point.distance_squared_to(point)

        if dist_squared_pin_to_closest_point < sum_radii_square:
            b_square = (pin.pos - closest_point).length_squared()
            c_square = sum_radii_square

            a = math.sqrt(c_square - b_square)
            self.pos = closest_point - (closest_point - self.pos).normalize() * a

            normal = (self.pos - pin.pos).normalize()

            dot_product = self.vel.dot(normal)

            if dot_product < 0:
                # reflect collision
                self.vel = self.vel - 2 * dot_product * normal

                # dampen velocity on each collision
                self.vel *= 0.9

            return True
        return False
    
    def can_split(self):
        return self.split_count < self.max_split_count

    def split(self, balls: list[Ball]):
        self.split_count += 1
        color: pygame.Color = pygame.Color(self.color)
        color = color.lerp(pygame.Color("black"), 0.25)
        new_ball = Ball(self.radius * 0.9, color, self.pos)
        new_ball.vel = self.vel * 0.8
        new_ball.max_split_count = self.max_split_count - 1
        balls.append(new_ball)
