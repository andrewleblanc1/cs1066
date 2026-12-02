"""Load Harvard Ivy League game results from the recap markdown files."""

import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

IVY_TEAMS = ("Brown", "Columbia", "Cornell", "Dartmouth", "Penn", "Princeton", "Yale")
SEASON_PATTERN = re.compile(r"\d{4}-\d{2}\Z")
DATE_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}")


@dataclass(frozen=True)
class Game:
    season: str
    played_on: date
    opponent: str
    harvard_score: int
    opponent_score: int
    game_type: str
    source: str

    @property
    def margin(self) -> int:
        return self.harvard_score - self.opponent_score

    @property
    def result(self) -> str:
        if self.margin > 0:
            return "W"
        if self.margin < 0:
            return "L"
        return "T"


def get_seasons(recap_dir: Path) -> list[str]:
    """Return season directory names in chronological order."""
    if not recap_dir.is_dir():
        raise FileNotFoundError(f"Recap directory does not exist: {recap_dir}")
    return sorted(
        path.name
        for path in recap_dir.iterdir()
        if path.is_dir() and SEASON_PATTERN.fullmatch(path.name)
    )


def _normalize_team_name(name: str) -> str:
    name = re.sub(r"\*\*|__", "", name).strip()
    name = re.sub(r"^(?:No\.?\s*\d+|#\d+)\s*", "", name, flags=re.IGNORECASE)
    return name.strip()


def _parse_final_scores(markdown: str, source: Path) -> tuple[str, int, int]:
    section_start = re.search(r"^## Score by Quarter[ \t]*$", markdown, re.MULTILINE)
    if section_start is None:
        raise ValueError(f"Missing score-by-quarter section in {source}")

    next_section = re.search(r"^## ", markdown[section_start.end() :], re.MULTILINE)
    section_end = (
        section_start.end() + next_section.start()
        if next_section is not None
        else len(markdown)
    )
    section = markdown[section_start.end() : section_end]

    header: list[str] | None = None
    final_score_index: int | None = None
    scores: list[tuple[str, int]] = []

    for line in section.splitlines():
        if "|" not in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if header is None:
            if not cells or _normalize_team_name(cells[0]).lower() != "team":
                continue
            header = cells
            final_score_index = next(
                (
                    index
                    for index, cell in enumerate(header)
                    if cell.strip("*").lower() in {"f", "final"}
                ),
                None,
            )
            if final_score_index is None:
                raise ValueError(f"Missing final-score column in {source}")
            continue

        if final_score_index is None or len(cells) <= final_score_index:
            continue
        team = _normalize_team_name(cells[0])
        final_score = cells[final_score_index].strip("*").strip()
        if team and final_score.isdecimal():
            scores.append((team, int(final_score)))

    harvard_score = next(
        (score for team, score in scores if team.lower() == "harvard"), None
    )
    opponents = [
        (team, score) for team, score in scores if team.lower() != "harvard"
    ]
    if harvard_score is None or len(opponents) != 1:
        raise ValueError(f"Could not identify Harvard and one opponent in {source}")

    opponent, opponent_score = opponents[0]
    return opponent, harvard_score, opponent_score


def load_ivy_games(recap_dir: Path) -> list[Game]:
    """Parse Ivy League head-to-head games from each season's game recaps."""
    seasons = get_seasons(recap_dir)
    if not seasons:
        raise ValueError(f"No season folders found in {recap_dir}")

    games: list[Game] = []
    for season in seasons:
        for source in sorted((recap_dir / season).glob("*.md")):
            if source.name == "README.md":
                continue
            date_match = DATE_PATTERN.search(source.name)
            if date_match is None:
                raise ValueError(f"Missing game date in recap filename: {source}")
            played_on = date.fromisoformat(date_match.group())
            markdown = source.read_text(encoding="utf-8")
            opponent, harvard_score, opponent_score = _parse_final_scores(
                markdown, source
            )
            if opponent not in IVY_TEAMS:
                continue

            game_type_match = re.search(
                r"^\*\*Game:\*\*\s*(.+?)\s*$",
                markdown,
                re.MULTILINE,
            )
            game_type = game_type_match.group(1) if game_type_match else "Ivy League"
            games.append(
                Game(
                    season=season,
                    played_on=played_on,
                    opponent=opponent,
                    harvard_score=harvard_score,
                    opponent_score=opponent_score,
                    game_type=game_type,
                    source=source.name,
                )
            )

    if not games:
        raise ValueError(f"No Ivy League games found in {recap_dir}")
    return sorted(games, key=lambda game: game.played_on)
