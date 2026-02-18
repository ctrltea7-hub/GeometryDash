import pygame
#test
class Player:
    # Physics Constants
    GRAVITY = 0.8

    def __init__(self, x, y, width, height, color):
        """
        Initializes the Player square with position, dimensions, and color.
        
        Args:
            x (int): The starting x-coordinate.
            y (int): The starting y-coordinate.
            width (int): The width of the square.
            height (int): The height of the square.
            color (tuple): The RGB color of the player.
        """
        self.color = color
        # Using pygame.Rect to manage position and size in one object
        self.rect = pygame.Rect(x, y, width, height)
        
        # Physics attributes
        self._velocity_x = 0
        self._velocity_y = 0
        self._is_on_ground = False
    # Getter and Setter for velocity_y
    def get_velocity_y(self):
        return self._velocity_y

    def set_velocity_y(self, new_velocity):
        # Validation logic: Clamping velocity if needed (example: maximum fall speed)
        max_fall_speed = 15
        if new_velocity > max_fall_speed:
            self._velocity_y = max_fall_speed
        elif new_velocity < -max_fall_speed:
            self._velocity_y = -max_fall_speed
        else:
            self._velocity_y = new_velocity

    # Getter and Setter for is_on_ground
    def get_is_on_ground(self):
        return self._is_on_ground

    def set_is_on_ground(self, value):
        self._is_on_ground = value

    def update(self, ground_y):
        """Updates the player's position and velocity each frame."""
        # Apply gravity to vertical velocity
        current_vel = self.get_velocity_y()
        self.set_velocity_y(current_vel + self.GRAVITY)
        
        # Update vertical position
        self.rect.y += self.get_velocity_y()

        # Floor collision
        if self.rect.bottom >= ground_y:
            self.rect.bottom = ground_y
            self.set_velocity_y(0)
            self.set_is_on_ground(True)
        else:
            self.set_is_on_ground(False)

        # Physics Debugging (Nexus terminal)
        print(f"X: {self.rect.x}, Y: {self.rect.y} | vX: {self._velocity_x}, vY: {self.get_velocity_y():.2f}")
    def jump(self):
        """Applies an upward force if the player is on the ground."""
        if self.get_is_on_ground():
            self.set_velocity_y(-12)  # Jump strength
            self.set_is_on_ground(False)

    def draw(self, surface):
        """
        Draws the player square onto the given surface.
        
        Args:
            surface (pygame.Surface): The screen surface to draw on.
        """
        pygame.draw.rect(surface, self.color, self.rect)

if __name__ == "__main__":
    # Example of instantiating the Player class
    # Creating a player at (100, 500) with size 50x50 and a yellow color
    test_player = Player(100, 500, 50, 50, (255, 255, 0))
    print(f"Created player at {test_player.rect.topleft} with color {test_player.color}")
