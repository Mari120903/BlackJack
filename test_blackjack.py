import unittest
from unittest.mock import patch

import blackjack


class BlackjackRegressionTests(unittest.TestCase):
    def test_interactive_natural_blackjack_skips_player_prompts(self):
        with patch("blackjack.crear_mazo_partida", return_value=[10, 10, 1, 10]), \
                patch("builtins.input", side_effect=["", "n"]) as prompt:
            result = blackjack.jugar_interactivo()

        self.assertEqual(result, 115)
        self.assertEqual(prompt.call_count, 2)

    def test_interactive_dealer_blackjack_skips_player_prompts(self):
        with patch("blackjack.crear_mazo_partida", return_value=[10, 1, 8, 10]), \
                patch("builtins.input", side_effect=["", "n"]) as prompt:
            result = blackjack.jugar_interactivo()

        self.assertEqual(result, 90)
        self.assertEqual(prompt.call_count, 2)

    def test_interactive_double_down_applies_double_loss_to_bankroll(self):
        with patch("blackjack.crear_mazo_partida", return_value=[2, 10, 7, 4, 5]), \
                patch("builtins.input", side_effect=["", "n", "s", "n"]):
            result = blackjack.jugar_interactivo(reshuffle_threshold=1)

        self.assertEqual(result, 80)

    def test_interactive_does_not_offer_double_without_sufficient_bankroll(self):
        with patch("blackjack.crear_mazo_partida", return_value=[2, 10, 7, 4, 5]), \
                patch("builtins.input", side_effect=["", "n", "s", "n"]) as prompt:
            result = blackjack.jugar_interactivo(
                reshuffle_threshold=1, dinero_inicial=15, apuesta_base=10)

        self.assertEqual(result, 5)
        self.assertEqual(prompt.call_count, 4)

    def test_interactive_surrender_updates_bankroll_by_half_the_bet(self):
        with patch("blackjack.crear_mazo_partida", return_value=[10, 6, 10, 8, 8]), \
                patch("builtins.input", side_effect=["", "s", "n"]):
            result = blackjack.jugar_interactivo(reshuffle_threshold=1)

        self.assertEqual(result, 95)

    def test_invalid_hand_bets_are_rejected_until_valid(self):
        with patch("builtins.input", side_effect=["NaN", "11", "5"]) as prompt:
            bet = blackjack.pedir_apuesta(10, 5)

        self.assertEqual(bet, 5)
        self.assertEqual(prompt.call_count, 3)

    def test_simulation_disables_double_when_bankroll_cannot_cover_it(self):
        with patch("blackjack.jugar_mano_basica", return_value=("push", 0, [], [], [])) as play_hand:
            blackjack.apuesta_con_opciones([], 1, 17, 15, 10, allow_double=True)

        self.assertFalse(play_hand.call_args.kwargs["allow_double"])

    def test_simulation_allows_double_when_bankroll_covers_both_wagers(self):
        with patch("blackjack.jugar_mano_basica", return_value=("push", 0, [], [], [])) as play_hand:
            blackjack.apuesta_con_opciones([], 1, 17, 20, 10, allow_double=True)

        self.assertTrue(play_hand.call_args.kwargs["allow_double"])

    def test_simulation_rejects_invalid_configuration(self):
        with self.assertRaises(ValueError):
            blackjack.ruina_del_jugador(0, 17, 100, 10)
        with self.assertRaises(ValueError):
            blackjack.ruina_del_jugador(1, 22, 100, 10)
        with self.assertRaises(ValueError):
            blackjack.ruina_del_jugador(1, 17, 0, 10)
        with self.assertRaises(ValueError):
            blackjack.ruina_del_jugador(1, 17, 100, float("nan"))
        with self.assertRaises(ValueError):
            blackjack.ruina_del_jugador(1, 17, 100, 10, betting_strategy="unknown")


if __name__ == "__main__":
    unittest.main()
