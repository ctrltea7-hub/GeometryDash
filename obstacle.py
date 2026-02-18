import pygame
#test
class Obstacle:
    def __init__(self, x, y, width, height, speed):
        """
        Initializes the base Obstacle class with shared logic for all obstacles.
        
        Args:
            x (int): The starting x-coordinate.
            y (int): The starting y-coordinate.
            width (int): The width of the obstacle.
            height (int): The height of the obstacle.
            speed (int): The speed at which the obstacle moves left.
        """
        # Store position and dimensions in a pygame.Rect for easy collision and bounding box management
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed

    def check_offscreen(self, screen_width=800):
        """
        Checks if the obstacle has moved off the screen boundaries.
        Returns True if the obstacle is no longer visible.
        """
        # Return True if the obstacle is off the left edge (rect.right < 0)
        # or off the right edge (rect.left > screen_width)
        return self.rect.right < 0 or self.rect.left > screen_width

    def update(self):
        """
        Updates the obstacle's position by moving it to the left.
        """
        self.rect.x -= self.speed

    def draw(self, surface):
        """
        Placeholder draw method to be overridden by child classes (Spike, Block).
        
        Args:
            surface (pygame.Surface): The screen surface to draw on.
        """
        pass

class Spike(Obstacle):
    def __init__(self, x, y, width, height, speed):
        """
        Initializes a triangular spike obstacle.
        
        Args:
            x (int): Starting x-coordinate.
            y (int): Starting y-coordinate.
            width (int): Width of the spike.
            height (int): Height of the spike.
            speed (int): Speed at which the spike moves.
        """
        # Call the parent constructor
        super().__init__(x, y, width, height, speed)
        
        # Adjust hit-area: Shrink the rect slightly (inflate with negative values)
        # This makes the triangular collision feel fairer by removing dead space in the corners.
        self.rect.inflate_ip(-width * 0.15, -height * 0.15)

    def draw(self, surface):
        """
        Overrides the draw method to render the spike as a triangle.
        """
        # Define the three points of the triangle based on the Rect
        # (Top-center, Bottom-left, Bottom-right)
        points = [
            (self.rect.centerx, self.rect.top),
            (self.rect.left, self.rect.bottom),
            (self.rect.right, self.rect.bottom)
        ]
        
        # Draw the spike in a bright red color
        pygame.draw.polygon(surface, (255, 60, 60), points)
class Block(Obstacle):
    def __init__(self, x, y, width, height, speed):
        """
        Initializes a rectangular block obstacle.
        
        Args:
            x (int): Starting x-coordinate.
            y (int): Starting y-coordinate.
            width (int): Width of the block.
            height (int): Height of the block.
            speed (int): Speed at which the block moves.
        """
        # Call the parent constructor to set up the position and speed
        # Blocks use the standard rectangular hitbox, so no adjustments are needed.
        super().__init__(x, y, width, height, speed)

    def draw(self, surface):
        """
        Overrides the draw method to render the block as a solid rectangle.
        """
        # Draw the main block body in a distinct blue color
        pygame.draw.rect(surface, (0, 150, 255), self.rect)
        # Draw a white outline to give it a "Geometry Dash" block aesthetic
        pygame.draw.rect(surface, (255, 255, 255), self.rect, 2)
