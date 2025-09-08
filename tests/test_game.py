# """Broad tests for the game as a whole"""
# from wizard.game import WizardGame
# import pytest

# def test_player_join():
#     game = WizardGame()

#     assert game.player_list() == []

#     game.join("Sally")
#     game.join("John")
#     game.join("Dave")
    
#     for name in ("Sally", "John", "Dave"):
#         assert name in game.player_list()

# def test_initial_game_state():
#     """
#     Test initial properties of the game. Only round is considered right now
#     """
#     # Default arg test
#     game = WizardGame()
#     assert game.round == 1

#     game = WizardGame(start_round=2)
#     assert game.round == 2

# @pytest.mark.parametrize("start", [0, -1, 1.2])
# def test_invalid_round_args(start):
#     with pytest.raises(ValueError):
#         game = WizardGame(start_round=start)

# WIP