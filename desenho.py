import pygame  # precisa aqui também, por causa do pygame.display.flip()


def desenhar(screen, fonte, text, enemies_life, mana, enemy_defeated):
    screen.fill((30, 30, 60))
    image = fonte.render(text, True, (255, 0, 0))
    screen.blit(image, (5, 500))

    if enemy_defeated:
        win_image = fonte.render("Inimigo derrotado!", True, (0, 255, 0))
        screen.blit(win_image, (5, 300))

    life_image = fonte.render(f"Vida: {enemies_life}", True, (255, 255, 255))
    screen.blit(life_image, (5, 50))
    mana_image = fonte.render(f"Mana: {mana}", True, (80, 160, 255))
    screen.blit(mana_image, (5, 100))
    pygame.display.flip()