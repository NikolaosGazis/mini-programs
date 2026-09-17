### Libraries/Packages ###
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans


### Functions/Methods ###
def load_data(file_path):
    try:
        df = pd.read_csv(file_path, delimiter=';')
        required_columns = [
            'name', 'age', 'position', 'height', 'weight', 'pre. foot', 'top speed',
            'distance coverage', '% passing', '% dribbling', '% tackling', 'missed days',
            'starts', 'minutes', 'goals', 'assists'
        ]
        df.columns = df.columns.str.strip().str.lower()
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Missing Columns in dataset: {missing_columns}")
        return df
    
    except Exception as e:
        print(f"Error loading the dataset: {e}")
        return None


def data_cleaning(df):
    numeric_cols = df.select_dtypes(include=np.number).columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
    
    # Process Outliers using IQR #
    for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            df[col]= np.clip(df[col], lower_bound, upper_bound)
    
    return df


def normalize_data(df):
    scaler = MinMaxScaler()
    
    numerical_cols = ['top speed','distance coverage', '% passing', '% dribbling', '% tackling', 
                    'heart_rate', 'missed_days', 'minutes', 'goals', 'assists']
    numerical_cols = [col for col in numerical_cols if col in df.columns]
    
    df[numerical_cols] = scaler.fit_transform(df[numerical_cols])
    
    return df


def weights(df):
    position_weights = {
        'GK': {'top speed': 0.1, '% passing': 0.1, 'distance coverage': 0.1},
        'RB': {'top speed': 0.2, 'distance coverage': 0.2, '% tackling': 0.2, 'assists': 0.1},            
        'LB': {'top speed': 0.2, 'distance coverage': 0.2, '% tackling': 0.2, 'assists': 0.1},            
        'CD': {'top speed': 0.2, '% passing': 0.2, '% tackling': 0.2},
        'CM': {'top speed': 0.2, '% passing': 0.2, '% tackling': 0.1, 'distance coverage': 0.2, 'assists': 0.2},
        'RW': {'top speed': 0.3, '% dribbling': 0.3, 'distance coverage': 0.3, 'goals': 0.4, 'assists': 0.2},
        'LW': {'top speed': 0.3, '% dribbling': 0.3, 'distance coverage': 0.3, 'goals': 0.4, 'assists': 0.2},
        'AM': {'top speed': 0.2, '% dribbling': 0.2, '% passing': 0.4, 'assists': 0.4, 'goals': 0.2},
        'ST': {'top speed': 0.2, '% dribbling': 0.1, 'distance coverage': 0.1, 'goals': 0.5, 'assists': 0.1}
    }
    
    def calculate_score(row):
        weights = position_weights.get(row['position'],  {})
        score = sum(row[attribute] * weight for attribute, weight in weights.items())
        
        if row['pre. foot'] == 'Both':
            score += 0.05
        
        return score
    
    df['player_score'] = df.apply(calculate_score, axis=1)
    return df


def apply_pca(df):
    features = ['top speed', 'distance coverage', '% passing', '% dribbling', '% tackling', 'heart_rate', 
                'missed_days', 'minutes', 'goals', 'assists']

    features = [col for col in features if col in df.columns]

    pca = PCA(n_components=2)
    df[['pca1', 'pca2']] = pca.fit_transform(df[features])
    
    return df


def cluster_players(df):
    kmeans = KMeans(n_clusters=3, random_state=42)
    df['cluster'] = kmeans.fit_predict(df[['pca1', 'pca2']])
    
    return df


def visualize_clusters(df):
    sns.scatterplot(x='pca1', y='pca2', hue='cluster', data=df, palette='viridis')
    plt.title('Player Clusters')
    plt.show()


def visualize_score(df):
    df = df.sort_values(by='player_score', ascending=False)
    sns.barplot(x='name', y='player_score', hue='position', data=df)
    plt.xticks(rotation=90)
    plt.title('Player Score by Position')
    plt.show()


### Core ###
def main():
    #file_path = 'data.csv'
    data = load_data(file_path)
    
    if data is not None:
        data = data_cleaning(data)
        data = normalize_data(data)
        data = weights(data)
        data = apply_pca(data)
        data = cluster_players(data)
        visualize_clusters(data)
        visualize_score(data)


### Execute the program ###
if __name__ == "__main__":
    main()


"""
~ Notes ~
"""