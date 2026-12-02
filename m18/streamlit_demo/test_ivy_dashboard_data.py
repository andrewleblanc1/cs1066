import unittest
from pathlib import Path

from ivy_dashboard_data import IVY_TEAMS, get_seasons, load_ivy_games

RECAP_DIR = Path(__file__).parent / "recaps"


class IvyDashboardDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.games = load_ivy_games(RECAP_DIR)

    def test_archive_has_a_five_season_window(self) -> None:
        seasons = get_seasons(RECAP_DIR)
        self.assertGreaterEqual(len(seasons), 5)
        self.assertEqual(seasons, sorted(seasons))
        self.assertTrue(
            all(season in seasons for season in {game.season for game in self.games})
        )

    def test_results_are_limited_to_ivy_opponents(self) -> None:
        self.assertTrue(self.games)
        self.assertTrue(all(game.opponent in IVY_TEAMS for game in self.games))

    def test_parses_regular_season_and_tournament_scores(self) -> None:
        expected = {
            ("2026-27", "2027-01-02", "Dartmouth"): (75, 35),
            ("2032-33", "2033-03-12", "Princeton"): (71, 66),
        }
        for (season, played_on, opponent), scores in expected.items():
            game = next(
                game
                for game in self.games
                if game.season == season
                and game.played_on.isoformat() == played_on
                and game.opponent == opponent
            )
            self.assertEqual((game.harvard_score, game.opponent_score), scores)


if __name__ == "__main__":
    unittest.main()
