import pygame

# pixels per second!

GRAVITY = pygame.Vector2(0, 3)
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
NUM_BALLS = 1


def closest_point_on_line(
    point: pygame.Vector2, line_start: pygame.Vector2, line_end: pygame.Vector2
):
    # Vector representing the segment
    line_vec = line_end - line_start

    # Vector from start of line to target point
    point_vec = point - line_start

    # Calculate squared length to avoid expensive square root
    line_len_sq = line_vec.length_squared()

    # Handle case where start and end points are the same
    if line_len_sq == 0:
        return line_start

    # Project point_vec onto line_vec and normalize by squared length
    # This gives 't', the fractional distance along the segment (0.0 to 1.0)
    t = point_vec.dot(line_vec) / line_len_sq

    # Clamp t to ensure the point stays on the segment
    # In 2026, pygame.math.clamp is standard for this purpose
    t = pygame.math.clamp(t, 0, 1)

    # Final point is start + (fractional distance * vector)
    return line_start + (line_vec * t)
