import pandas as pd
import numpy as np


def perform_analysis():
    #Load the cleaned CSV
    csv_path = "data/cleaned_trends.csv"
    df = pd.read_csv(csv_path)

    print("--- TrendPulse Data Analysis ---")

    # NumPy/Pandas to calculate average score per category

    category_stats = df.groupby('category').agg({
        'score': ['mean', 'max'],
        'num_comments': 'sum'
    }).reset_index()

    print("\nSummary by Category:")
    print(category_stats)


    max_score_idx = np.argmax(df['score'])
    top_story = df.iloc[max_score_idx]

    print(f"\n Top Trending Story: {top_story['title']}")
    print(f"Category: {top_story['category']} | Score: {top_story['score']}")


if __name__ == "__main__":
    perform_analysis()