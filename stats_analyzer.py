import pandas as pd
import matplotlib.pyplot as plt


def analyze_batting_average(df, player=None):
    """
    Calculate batting average for a player or overall.
    df: pandas DataFrame with columns 'H' for hits and 'AB' for at bats.
    player: optional player name to filter by 'Player' column.
    """
    if player:
        player_df = df[df['Player'] == player]
        hits = player_df['H'].sum()
        at_bats = player_df['AB'].sum()
        return hits / at_bats if at_bats else 0.0
    else:
        hits = df['H'].sum()
        at_bats = df['AB'].sum()
        return hits / at_bats if at_bats else 0.0


def plot_batting_averages(df, top_n=10):
    """
    Plot batting averages for the top N players in the DataFrame.
    """
    df = df.copy()
    df['BA'] = df['H'] / df['AB']
    top_players = df[['Player', 'BA']].sort_values('BA', ascending=False).head(top_n)

    plt.figure()
    plt.bar(top_players['Player'], top_players['BA'])
    plt.title(f'Top {top_n} Batting Averages')
    plt.xlabel('Player')
    plt.ylabel('Batting Average')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    # Example usage
    filename = input("Enter path to CSV file: ")
    df = pd.read_csv(filename)

    player_name = input("Enter player name to analyze (leave blank for all players): ").strip()
    if player_name:
        avg = analyze_batting_average(df, player=player_name)
        print(f"{player_name}'s batting average: {avg:.3f}")
    else:
        avg = analyze_batting_average(df)
        print(f"Overall batting average: {avg:.3f}")

    plot_choice = input("Plot top batting averages? (y/n): ").lower()
    if plot_choice == 'y':
        try:
            top_n = int(input("How many top players to plot? (default 10): ") or "10")
        except ValueError:
            top_n = 10
        plot_batting_averages(df, top_n)
