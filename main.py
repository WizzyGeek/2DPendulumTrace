
import pygame
from collections import deque

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
dt = 0

middle = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

ball = middle.copy()

# Setup an elliptical well of potential
# start at middle, zero

# when a key is pressed a force is applied
# in that direction

# the potential applies a force as function of ball position
# The net force is the applied force plus potential force
# results in net displacement

# if it is oscillating on one axis, that is okay
# while osicillating on one axis, another axis gets addded
# Two cases, x and y springs are unrelated
# two seperate oscillators ploted togather basically

# Pros: simple, depends on phase and aplitude of both oscillations purely


# 2 fixed spring model

# X-axis and y-axis interlinked
# lateral oscillation stretches y-axis spring
# With same frequncy it is simplified to single center fixed spring


# Center fixed model
# Calculate net force every iteration
# Update Velocity
# Update position
# 2nd Order DE system, we will use naive method

k = 5 # spring stiffness
c = 0.1 # dampening factor
m = 1 # ball mass

vel = pygame.Vector2(0, 0) # linear guy
# nf (net force) is higher order

fx, fy = 360, 360

trail_surface = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)
MLEN = 1000
trail_points = deque([(ball.x, ball.y)] * MLEN, maxlen=MLEN)

while True:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            raise SystemExit()

    trail_points.pop()
    trail_points.insert(0, (ball.x, ball.y))

    trail_surface.fill((0, 0, 0, 0), special_flags=pygame.BLEND_RGBA_MULT)


    if len(trail_points) > 1:
        # The thickness of the line can also be varied based on index for extra effect
        pygame.draw.lines(trail_surface, (200, 200, 250), False, trail_points, 2)


    # Potential Field Force (Imagine a singularity at center)
    pff = ((middle - ball) * k)
    nf = pff - (c * vel) # Net Force

    # fill the screen with a color to wipe away anything from last frame
    screen.fill((40, 40, 50))
    screen.blit(trail_surface, (0, 0))

    pygame.draw.circle(screen,  (200, 200, 250), ball, 10)

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        nf.y -= fy
    if keys[pygame.K_s]:
        nf.y += fy
    if keys[pygame.K_a]:
        nf.x -= fx
    if keys[pygame.K_d]:
        nf.x += fx

    na = nf / m
    dt = clock.tick(60) / 1000
    vel = vel + na * dt
    ball = ball + vel * dt

    # flip() the display to put your work on screen
    pygame.display.flip()
    # print(pff, na, vel, ball, middle)

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.

pygame.quit()
