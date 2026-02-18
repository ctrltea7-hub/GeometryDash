import pygame
import random
from player import Player
from obstacle import Spike, Block

#test

class Game:
    def __init__(self, width=800, height=600):
        # Initialize Pygame
        pygame.init()
        
        # Screen configuration
        self.screen_width = width
        self.screen_height = height
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Pixel-Art Geometry Dash Clone")
        self.font = pygame.font.SysFont("Arial", 20)
        # Game state
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Instantiate the player
        # Starting in the middle-ish, 50x50 size, yellow color
        self.ground_y = height - 50
        self.player = Player(100, self.ground_y - 50, 50, 50, (255, 255, 0))
        
        # Obstacles list and spawning logic
        self.obstacles = []
        self.spawn_timer = 0
        self.spawn_interval = 1.5  # Spawn a new obstacle every 1.5 seconds

    def run(self):
        """Main game loop."""
        while self.running:
            # Calculate delta time (time since last frame in seconds)
            dt = self.clock.tick(60) / 1000.0
            
            self._handle_events()
            self._update(dt)
            self._draw()
            
        pygame.quit()

    def _handle_events(self):
        """Handle basic event polling for quitting and player input."""
        for event in pygame.event.get():
            # Check for window close
            if event.type == pygame.QUIT:
                self.running = False
            
            # Check for key presses
            elif event.type == pygame.KEYDOWN:
                # Cleanly exit on Escape key
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                
                # Spacebar or Up arrow for jumping (interaction)
                # Spacebar or Up arrow for jumping (interaction)
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                    print("Jump triggered!")
                    self.player.jump()

    def _update(self, dt):
        """Update game state."""
        self.player.update(self.ground_y)
        
        # Increment timer by delta time
        self.spawn_timer += dt
        
        # Check if it's time to spawn a new obstacle
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            
            # Randomly pick Spike or Block
            # (Note: obstacles spawn at the right edge of the screen)
            if random.random() < 0.5:
                # Spike: width 40, height 40, speed 5 (placeholder speed)
                new_obstacle = Spike(self.screen_width, self.ground_y - 40, 40, 40, 5)
            else:
                # Block: width 40, height 40, speed 5 (placeholder speed)
                new_obstacle = Block(self.screen_width, self.ground_y - 40, 40, 40, 5)
                
            self.obstacles.append(new_obstacle)

        # Update and move all active obstacles
        for obstacle in self.obstacles:
            obstacle.update()
            
        # Clean up obstacles that have moved off the screen
        # We use a list comprehension to keep only obstacles that are not off-screen
        self.obstacles = [obs for obs in self.obstacles if not obs.check_offscreen(self.screen_width)]

    def _draw(self):
        """Render the background, player, and obstacles onto the display window."""
        self.screen.fill((30, 30, 30))  # Fill screen with dark gray
        
        # Draw the ground for reference
        pygame.draw.line(self.screen, (255, 255, 255), (0, self.ground_y), (self.screen_width, self.ground_y), 2)
        
        # Draw all active obstacles
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)
        
        # Draw the player
        self.player.draw(self.screen)
        
        # Display X and Y coordinates on screen
        coords_text = f"X: {self.player.rect.x}, Y: {self.player.rect.y} | Obstacles: {len(self.obstacles)}"
        text_surface = self.font.render(coords_text, True, (255, 255, 255))
        self.screen.blit(text_surface, (10, 10))
        
        pygame.display.flip()

