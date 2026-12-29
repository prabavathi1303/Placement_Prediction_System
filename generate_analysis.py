import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
BASE_DIR = Path(__file__).resolve().parent

data = pd.read_csv(BASE_DIR / 'dataset' / 'placement_data.csv')

# Count placement status
placement_counts = data['PlacementStatus'].value_counts()

# Create bar graph
plt.figure(figsize=(8, 5))

placement_counts.plot(
    kind='bar',
    color=['green', 'red']
)

plt.title('Student Placement Status Analysis')
plt.xlabel('Placement Status')
plt.ylabel('Number of Students')

plt.xticks(rotation=0)
plt.tight_layout()

# Create static folder
static_path = BASE_DIR / 'predictor' / 'static' / 'predictor'
static_path.mkdir(parents=True, exist_ok=True)

# Save graph
plt.savefig(static_path / 'placement_analysis.png')

plt.close()

print("Analysis graph generated successfully!")