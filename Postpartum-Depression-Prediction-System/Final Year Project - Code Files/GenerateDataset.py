import pandas as pd
import numpy as np

# Set seed for reproducibility
np.random.seed(42)

def generate_epds_responses(num_samples=3000):
    data = []
    for _ in range(num_samples):
        responses = np.random.randint(0, 4, size=10)  # Each question: 0 to 3
        total_score = responses.sum()

        # Assign risk based on score
        if total_score <= 9:
            risk = "Low"
        elif total_score <= 12:
            risk = "Mild"
        elif total_score <= 19:
            risk = "Moderate"
        else:
            risk = "High"

        record = list(responses) + [total_score, risk]
        data.append(record)

    columns = [f"Q{i+1}" for i in range(10)] + ["Total_Score", "Risk_Level"]
    df = pd.DataFrame(data, columns=columns)
    return df

# Generate dataset
df = generate_epds_responses()
df.to_csv("epds_synthetic_dataset.csv", index=False)

print(df.head())