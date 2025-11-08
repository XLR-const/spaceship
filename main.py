import pygame
from config import *
from game.instruction_screen import InstructionScreen
from game.game import Game
from ui.button import Button

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('Space Defender')
    clock = pygame.time.Clock()
    
    instruction_screen = InstructionScreen()
    game = Game(instruction_screen)
    restart_button = Button(300, 320, 200, 60, "RESTART")
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            
            if instruction_screen.active:
                if instruction_screen.handle_events(event):
                    pass
            else:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if game.game_over and restart_button.is_clicked(event):
                        game.reset()
                    elif not game.game_over:
                        game.ship.mouse_held = True
                        game.ship.shoot()
                elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    game.ship.mouse_held = False

        screen.fill(BLACK)
        
        if instruction_screen.active:
            instruction_screen.draw(screen)
        else:
            if not game.game_over:
                game.ship.move(pygame.key.get_pressed())
                game.update_spawn_chance()
                game.spawn_meteor()
                game.spawn_star()
                game.spawn_rescue_pod()
                
                # Обновляем разные типы объектов соответствующими методами
                game.update_falling_objects(game.meteors)
                game.update_falling_objects(game.stars)
                game.update_falling_objects(game.rescue_pods)
                game.update_effects(game.explosions)
                game.update_effects(game.healing_effects)
                game.update_effects(game.punishment_effects)
                
                game.update_punishment_message()
                game.check_collisions()

            # Отрисовка всех объектов
            game.ship.draw(screen)
            for obj_list in [game.meteors, game.stars, game.rescue_pods, 
                           game.explosions, game.healing_effects, game.punishment_effects]:
                for obj in obj_list:
                    obj.draw(screen)
                    
            game.draw_ui(screen)
            
            if game.game_over:
                game.draw_game_over(screen)
                restart_button.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()