from pathlib import Path

import pandas as pd
import streamlit as st

from ivy_dashboard_data import Game, IVY_TEAMS, get_seasons, load_ivy_games

RECAP_DIR = Path(__file__).parent / "recaps"
SEASONS_PER_WINDOW = 5


@st.cache_data
def load_dashboard_games(recap_dir: str) -> list[Game]:
    return load_ivy_games(Path(recap_dir))


st.set_page_config(page_title="Harvard vs. the Ivy League", page_icon=":material/sports:")
st.title("Harvard vs. the Ivy League")
st.caption(
    "Compare Harvard women's basketball results against an Ivy opponent "
    "across any five consecutive seasons in the recap archive."
)

seasons = get_seasons(RECAP_DIR)
if len(seasons) < SEASONS_PER_WINDOW:
    st.error(
        f"At least {SEASONS_PER_WINDOW} seasons are needed; "
        f"the recap archive contains {len(seasons)}."
    )
    st.stop()

season_windows = [
    seasons[index : index + SEASONS_PER_WINDOW]
    for index in range(len(seasons) - SEASONS_PER_WINDOW + 1)
]
window_labels = [
    f"{window[0]} to {window[-1]}" for window in season_windows
]

with st.sidebar:
    st.header("Comparison")
    opponent = st.selectbox(
        "Ivy League opponent",
        IVY_TEAMS,
        index=IVY_TEAMS.index("Princeton"),
        key="ivy_opponent",
    )
    selected_window_label = st.selectbox(
        "Five-season window",
        window_labels,
        index=len(window_labels) - 1,
        key="season_window",
    )

selected_window = season_windows[window_labels.index(selected_window_label)]
games = load_dashboard_games(str(RECAP_DIR))
selected_games = [
    game
    for game in games
    if game.opponent == opponent and game.season in selected_window
]

st.subheader(f"Harvard vs. {opponent}")
st.caption(
    f"{selected_window[0]} through {selected_window[-1]} · "
    "Includes regular-season and Ivy Tournament games."
)

if not selected_games:
    st.info("No head-to-head games were found for this selection.")
    st.stop()

wins = sum(game.result == "W" for game in selected_games)
losses = sum(game.result == "L" for game in selected_games)
ties = sum(game.result == "T" for game in selected_games)
record = f"{wins}-{losses}" + (f"-{ties}" if ties else "")
average_margin = sum(game.margin for game in selected_games) / len(selected_games)

metric_columns = st.columns(3)
metric_columns[0].metric("Harvard record", record)
metric_columns[1].metric("Games played", len(selected_games))
metric_columns[2].metric("Average point margin", f"{average_margin:+.1f}")

score_rows = [
    {
        "Game": f"{game.season} · {game.played_on.strftime('%b %d')}",
        "Harvard": game.harvard_score,
        opponent: game.opponent_score,
    }
    for game in selected_games
]
scores = pd.DataFrame(score_rows)

st.subheader("Final scores by game")
st.bar_chart(
    scores,
    x="Game",
    y=["Harvard", opponent],
    horizontal=True,
    sort=False,
    stack=False,
    alt=f"Final scores for Harvard and {opponent} in each game",
)

results = pd.DataFrame(
    [
        {
            "Season": game.season,
            "Date": game.played_on.strftime("%b %d, %Y"),
            "Game type": game.game_type,
            "Harvard": game.harvard_score,
            opponent: game.opponent_score,
            "Margin": game.margin,
            "Result": game.result,
        }
        for game in selected_games
    ]
)
st.subheader("Game-by-game results")
st.dataframe(
    results,
    hide_index=True,
    alt=f"Harvard women's basketball results against {opponent}",
)
