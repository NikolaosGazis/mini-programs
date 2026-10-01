### Libraries/Packages ###
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import MinMaxScaler


### Parameters/Fixed Variables ###

## Global ##
RANDOM_SEED = 42
DATA_FILE = "academy_squad.csv"
SEASON_DAYS = 300  # Days in a season, used to turn missed days into availability.


## Squad ##
AGE_RANGE = (16, 19) # Greek U19, so nobody in the squad is older than 19.
AGE_PROFILE = (18.0, 1.0) # Mean and spread - a U19 squad sits mostly on 17 and 18.

SQUAD_COMPOSITION = { # 25 man squad - 3 keepers, 8 defenders, 6 midfielders, 8 attackers.
    "GK": 3,
    "CD": 4,
    "RB": 2,
    "LB": 2,
    "CM": 4,
    "AM": 2,
    "RW": 2,
    "LW": 2,
    "ST": 4,
}


POSITION_PROFILES = { # Mean value per position for every generated attribute.
    #     speed  dist   pass  drib  tackle   saves  goals  assists  height  weight
    "GK": (28.5,  4.5,   72,   20,     15,     68,   0.0,     0.2,    189,    82),
    "CD": (31.0,  9.3,   78,   35,     72,      0,   1.5,     0.8,    187,    80),
    "RB": (33.5, 10.8,   74,   52,     66,      0,   1.0,     3.5,    178,    72),
    "LB": (33.2, 10.9,   73,   53,     65,      0,   1.0,     3.6,    177,    71),
    "CM": (32.0, 11.6,   86,   58,     58,      0,   3.0,     4.5,    180,    74),
    "AM": (33.0, 10.4,   83,   72,     38,      0,   5.5,     7.0,    176,    70),
    "RW": (35.0, 10.2,   75,   78,     30,      0,   7.0,     6.0,    175,    69),
    "LW": (34.8, 10.1,   74,   79,     29,      0,   7.2,     5.8,    174,    69),
    "ST": (34.0,  9.6,   71,   66,     25,      0,  12.0,     3.0,    184,    78),
}


LEFT_FOOTED_CHANCE = { # Left backs and left wingers skew to their side.
    "GK": 0.20, "CD": 0.25, "RB": 0.10, "LB": 0.70, "CM": 0.25,
    "AM": 0.30, "RW": 0.15, "LW": 0.65, "ST": 0.25,
}

## Scoring ##
POSITION_WEIGHTS = { # Raw importance per position, rescaled to sum to 1.0 - see Notes.
    "GK": {"% saves": 5, "% passing": 2, "availability": 2},
    "CD": {"% tackling": 4, "% passing": 2, "distance coverage": 1, "availability": 2},
    "RB": {"% tackling": 3, "distance coverage": 2, "top speed": 2,
           "assists per 90": 1, "availability": 2},
    "LB": {"% tackling": 3, "distance coverage": 2, "top speed": 2,
           "assists per 90": 1, "availability": 2},
    "CM": {"% passing": 4, "distance coverage": 3, "% tackling": 2,
           "assists per 90": 2, "availability": 2},
    "AM": {"% passing": 3, "% dribbling": 3, "assists per 90": 3,
           "goals per 90": 2, "availability": 2},
    "RW": {"% dribbling": 4, "top speed": 3, "goals per 90": 3,
           "assists per 90": 2, "availability": 2},
    "LW": {"% dribbling": 4, "top speed": 3, "goals per 90": 3,
           "assists per 90": 2, "availability": 2},
    "ST": {"goals per 90": 5, "% dribbling": 2, "top speed": 2,
           "distance coverage": 1, "availability": 2},
}

TWO_FOOTED_BONUS = 0.03  # A nudge, not enough to overturn an honest ranking.

# Derived from the weights, never typed out again - see Notes.
SCORING_COLUMNS = sorted({attr for attrs in POSITION_WEIGHTS.values() for attr in attrs})

# column: (position, worst, best) - scaled against a fixed range, see Notes.
POSITION_SPECIFIC_COLUMNS = {"% saves": ("GK", 50.0, 85.0)}

## Analysis ##
FEATURE_COLUMNS = [ # Fed to PCA and clustering, kept apart from scoring - see Notes.
    "top speed", "distance coverage", "% passing", "% dribbling",
    "% tackling", "goals per 90", "assists per 90", "availability",
]

CLIP_COLUMNS = [ # Only continuous measures, never counts or identity - see Notes.
    "top speed", "distance coverage", "% passing", "% dribbling", "% tackling",
]

REQUIRED_COLUMNS = [ # Every column a supplied CSV must carry.
    "name", "age", "position", "height", "weight", "pre. foot", "top speed",
    "distance coverage", "% passing", "% dribbling", "% tackling", "% saves",
    "missed days", "starts", "minutes", "goals", "assists",
]

CLUSTER_RANGE = range(2, 7)  # Candidate cluster counts for the elbow check.

FIRST_NAMES = [
    "Nikos", "Giorgos", "Dimitris", "Kostas", "Vassilis", "Panagiotis", "Thanasis",
    "Stelios", "Manolis", "Alexis", "Christos", "Petros", "Michalis", "Andreas",
    "Leonidas", "Fotis", "Ilias", "Spyros", "Marios", "Tasos", "Lefteris",
    "Grigoris", "Antonis", "Haris", "Pavlos",
]

LAST_NAMES = [
    "Papadopoulos", "Georgiou", "Nikolaou", "Vlachos", "Oikonomou", "Pappas",
    "Samaras", "Katsaros", "Dimitriou", "Makris", "Stamatis", "Rallis", "Zafiris",
    "Kyriakou", "Moraitis", "Lambrou", "Theodorou", "Angelidis", "Sideris",
    "Panagiotou", "Fotiadis", "Christou", "Benakis", "Drosos", "Tzanis",
]


### Squad Generation ###
def generate_squad(seed=RANDOM_SEED):
    # Builds a 25 man squad that behaves like a real academy season - see Notes.
    rng = np.random.default_rng(seed)

    names = [f"{first} {last}" for first, last in
             zip(rng.permutation(FIRST_NAMES), rng.permutation(LAST_NAMES))]

    rows = []
    for position, count in SQUAD_COMPOSITION.items():
        speed, dist, passing, drib, tackle, saves, goals, assists, height, weight = \
            POSITION_PROFILES[position]

        for _ in range(count):
            # Minutes are drawn first so goals and assists can be scaled by game time.
            # A squad player then cannot out-score a regular purely by luck.
            starts = int(np.clip(rng.normal(18, 7), 0, 30))
            minutes = int(np.clip(starts * 82 + rng.normal(120, 90), 0, 2700))
            played_90s = max(minutes / 90, 0.5)  # Floor avoids dividing by almost zero.

            rows.append({
                "name": names[len(rows)],
                "age": int(np.clip(rng.normal(*AGE_PROFILE), *AGE_RANGE)),
                "position": position,
                "height": int(np.clip(rng.normal(height, 5), 160, 205)),
                "weight": int(np.clip(rng.normal(weight, 5), 55, 100)),
                "pre. foot": pick_foot(rng, position),
                "top speed": round(float(np.clip(rng.normal(speed, 1.4), 24, 38)), 1),
                "distance coverage": round(
                    float(np.clip(rng.normal(dist, 0.7), 3, 14)), 1),
                "% passing": round(float(np.clip(rng.normal(passing, 6), 30, 99)), 1),
                "% dribbling": round(float(np.clip(rng.normal(drib, 9), 5, 99)), 1),
                "% tackling": round(float(np.clip(rng.normal(tackle, 9), 5, 99)), 1),
                "% saves": (round(float(np.clip(rng.normal(saves, 5), 0, 99)), 1)
                            if position == "GK" else 0.0),
                "missed days": int(np.clip(rng.gamma(1.6, 9), 0, 120)),
                "starts": starts,
                "minutes": minutes,
                "goals": int(np.clip(rng.poisson(goals * played_90s / 25), 0, 40)),
                "assists": int(np.clip(rng.poisson(assists * played_90s / 25), 0, 30)),
            })

    return pd.DataFrame(rows)


def pick_foot(rng, position):
    # Two footed players are rare, so they are drawn first and the rest split by position.
    if rng.random() < 0.08:
        return "Both"

    return "Left" if rng.random() < LEFT_FOOTED_CHANCE[position] else "Right"


def save_squad(df, file_path=DATA_FILE):
    # Semicolon delimited to match the format the original dataset used.
    df.to_csv(file_path, sep=";", index=False)
    print(f"[DATA] Generated a {len(df)} man squad -> {file_path}")

    return file_path


### Data Handling ###
def load_data(file_path):
    # Returns None on any failure, so main() can fall back to a generated squad.
    try:
        df = pd.read_csv(file_path, delimiter=";")
        df.columns = df.columns.str.strip().str.lower()

        missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
        if missing:
            raise ValueError(f"Missing columns in dataset: {missing}")

        print(f"[DATA] Loaded {len(df)} players from {file_path}")
        return df

    except Exception as error:
        print(f"[DATA] Could not load {file_path}: {error}")
        return None


def clean_data(df):
    df = df.copy()
    numeric_cols = df.select_dtypes(include=np.number).columns

    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())

    # IQR clip per position - squad wide would flag every keeper as an outlier.
    for _, group in df.groupby("position"):
        for col in CLIP_COLUMNS:
            q1, q3 = group[col].quantile(0.25), group[col].quantile(0.75)
            iqr = q3 - q1

            if iqr == 0:  # Constant within this position, nothing to clip.
                continue

            df.loc[group.index, col] = np.clip(
                group[col], q1 - 1.5 * iqr, q3 + 1.5 * iqr).astype(float)

    return df


def add_derived_features(df):
    # Totals reward game time, rates reward quality - see Notes.
    df = df.copy()
    played_90s = (df["minutes"] / 90).clip(lower=0.5)

    df["goals per 90"] = df["goals"] / played_90s
    df["assists per 90"] = df["assists"] / played_90s
    df["availability"] = (1 - df["missed days"] / SEASON_DAYS).clip(0, 1)

    return df


def normalize_data(df, columns):
    # Scales every feature to 0-1, so a percentage and a speed in km/h carry equal weight.
    df = df.copy()

    missing = [col for col in columns if col not in df.columns]
    if missing:  # Loud on purpose - silently dropped features hide broken scoring.
        raise KeyError(f"Cannot normalise, columns not found: {missing}")

    squad_wide = [col for col in columns if col not in POSITION_SPECIFIC_COLUMNS]
    df[squad_wide] = MinMaxScaler().fit_transform(df[squad_wide])

    # Position specific stats are scaled against their own fixed range instead.
    for col, (position, worst, best) in POSITION_SPECIFIC_COLUMNS.items():
        if col not in columns:
            continue

        rows = df["position"] == position
        df.loc[rows, col] = ((df.loc[rows, col] - worst) / (best - worst)).clip(0, 1)

    return df


### Scoring ###
def normalise_weights(weights=POSITION_WEIGHTS):
    # Rescales each position to sum to 1.0, so scores compare across positions.
    return {
        position: {attr: weight / sum(attrs.values()) for attr, weight in attrs.items()}
        for position, attrs in weights.items()
    }


def score_players(df):
    df = df.copy()
    weights = normalise_weights()

    def row_score(row):
        attrs = weights.get(row["position"])
        if attrs is None:
            return np.nan  # Unknown position, better left blank than silently zero.

        score = sum(row[attr] * weight for attr, weight in attrs.items())
        if row["pre. foot"] == "Both":
            score += TWO_FOOTED_BONUS

        return min(score, 1.0)  # Stops the bonus pushing anyone past a perfect 1.0.

    df["player score"] = df.apply(row_score, axis=1)

    return df


### Analysis ###
def apply_pca(df, columns=FEATURE_COLUMNS):
    df = df.copy()
    pca = PCA(n_components=2, random_state=RANDOM_SEED)
    df[["pca1", "pca2"]] = pca.fit_transform(df[columns])

    print(f"[PCA] 2 components explain {pca.explained_variance_ratio_.sum():.1%} "
          f"of the variance")

    return df


def choose_cluster_count(df, candidates=CLUSTER_RANGE):
    # Elbow method rather than a hardcoded 3 - the squad decides the grouping.
    inertias = {}
    for k in candidates:
        model = KMeans(n_clusters=k, random_state=RANDOM_SEED, n_init=10)
        model.fit(df[["pca1", "pca2"]])
        inertias[k] = model.inertia_

    # The elbow sits just after the largest single drop in inertia.
    ks = list(inertias)
    drops = {ks[i]: inertias[ks[i]] - inertias[ks[i + 1]] for i in range(len(ks) - 1)}
    best_k = max(drops, key=drops.get) + 1

    print(f"[KMEANS] Elbow suggests k={best_k}")

    return best_k


def cluster_players(df, n_clusters=None):
    df = df.copy()
    if n_clusters is None:
        n_clusters = choose_cluster_count(df)

    model = KMeans(n_clusters=n_clusters, random_state=RANDOM_SEED, n_init=10)
    df["cluster"] = model.fit_predict(df[["pca1", "pca2"]])

    return df


### Reporting ###
def score_format(value):
    # Three decimals everywhere, so columns line up in the printed tables.
    return f"{value:.3f}"


def report_squad(df, top_n=10):
    ranked = df.sort_values("player score", ascending=False)

    print(f"\n--- Top {top_n} of the squad ---")
    print(ranked.head(top_n)[["name", "position", "age", "player score", "cluster"]]
          .to_string(index=False, float_format=score_format))

    print("\n--- Best per position ---")
    best = ranked.groupby("position", as_index=False).first()
    print(best.sort_values("player score", ascending=False)[
        ["position", "name", "player score"]].to_string(
        index=False, float_format=score_format))

    print("\n--- Score spread per position ---")
    print(df.groupby("position")["player score"].agg(["count", "mean", "max"])
          .sort_values("mean", ascending=False).to_string(float_format=score_format))


def visualize_clusters(df):
    plt.figure(figsize=(9, 6))
    sns.scatterplot(x="pca1", y="pca2", hue="cluster", style="position",
                    data=df, palette="viridis", s=120)

    # Label every point, so a cluster can be read rather than just admired.
    for _, row in df.iterrows():
        plt.annotate(row["name"].split()[0], (row["pca1"], row["pca2"]),
                     fontsize=7, alpha=0.7, xytext=(4, 4), textcoords="offset points")

    plt.title("Player Clusters (PCA)")
    plt.tight_layout()
    plt.show()


def visualize_scores(df):
    ranked = df.sort_values("player score", ascending=False)

    plt.figure(figsize=(11, 6))
    sns.barplot(x="name", y="player score", hue="position", data=ranked, dodge=False)
    plt.xticks(rotation=75, ha="right")
    plt.ylim(0, 1)  # Fixed axis - every position is scored on the same 0-1 scale.
    plt.title("Player Score by Position")
    plt.tight_layout()
    plt.show()


### Core ###
def main():
    # Falls back to a generated squad, so the script always runs out of the box.
    if not os.path.exists(DATA_FILE):
        save_squad(generate_squad())

    data = load_data(DATA_FILE)
    if data is None:
        return

    data = clean_data(data)
    data = add_derived_features(data)
    data = normalize_data(data, sorted(set(FEATURE_COLUMNS) | set(SCORING_COLUMNS)))
    data = score_players(data)
    data = apply_pca(data)
    data = cluster_players(data)

    report_squad(data)
    visualize_clusters(data)
    visualize_scores(data)


### Execution ###
if __name__ == "__main__":
    main()


### Notes ###
"""
~ Notes ~

• POSITION_WEIGHTS / normalise_weights()
    The weights are written as raw importance and rescaled so each position sums to 1.0.
    Without that rescaling the maximum reachable score differed per position - a winger
    could reach 1.5 while a keeper capped at 0.3, so the ranking sorted positions rather
    than players, every single time.

• SCORING_COLUMNS
    Derived from POSITION_WEIGHTS instead of being written out a second time. Any attribute
    given a weight is therefore normalised by construction. Two hand maintained lists drift
    apart eventually, and a stat left at its raw value silently wrecks the scores of every
    position that depends on it.

• POSITION_SPECIFIC_COLUMNS
    Save percentage is 0 for every outfield player, so scaling it squad wide would push all
    three keepers to nearly full marks. Scaling it among keepers only is no better - with a
    sample of three, min-max always hands the best one 1.0 and the worst one 0.0 however
    close they really are. A fixed realistic range (50-85%) avoids both.

• FEATURE_COLUMNS
    Deliberately separate from the scoring weights. Scoring answers "how good is he",
    clustering answers "what kind of player is he" - mixing them makes both harder to read.

• CLIP_COLUMNS
    Only continuous measures are clipped. Counts (goals, starts) and identity columns (age,
    height) are left alone: clipping those drags a 20 goal striker back to average and turns
    an 18 year old into 17.25.

• add_derived_features()
    Raw goal and assist totals reward game time rather than quality, so both become per 90
    rates. Missed days become availability, where higher is better.

• generate_squad()
    The original dataset is minors' performance and biometric data, which should not be
    published. A seeded generator keeps the pipeline reproducible for anyone who clones the
    repo, and the squad is built so position drives every attribute.
"""
