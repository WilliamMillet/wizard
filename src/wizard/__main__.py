from wizard.game import WizardGame

if __name__ == "__main__":
    # Basic testing
    game = WizardGame()

    game.join("Will")
    game.join("John")
    game.join("Dave")
    game.play(num_rounds=3)
