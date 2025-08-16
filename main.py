import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
np.random.seed(42)  # for reproducibility
# Define number of emails sent for each group
n_emails = 1000
# Generate synthetic data for A/B test
data = {
    'Group': ['A'] * n_emails + ['B'] * n_emails,
    'Opened': np.concatenate([np.random.binomial(1, 0.25, n_emails), 
                              np.random.binomial(1, 0.30, n_emails)]), # Group B has higher open rate
    'Personalized': np.concatenate([np.random.choice(['Yes', 'No'], size=n_emails, p=[0.7, 0.3]),
                                    np.random.choice(['Yes', 'No'], size=n_emails, p=[0.3, 0.7])]) # Group A more personalized
}
df = pd.DataFrame(data)
# --- 2. Data Cleaning and Preparation ---
# (In this synthetic dataset, no cleaning is needed)
# --- 3. Analysis ---
# Calculate open rates for each group and personalization level
open_rates = df.groupby(['Group', 'Personalized'])['Opened'].mean().unstack()
# Calculate overall open rates for each group
overall_open_rates = df.groupby('Group')['Opened'].mean()
print("Open Rates by Group and Personalization:")
print(open_rates)
print("\nOverall Open Rates by Group:")
print(overall_open_rates)
# --- 4. Visualization ---
plt.figure(figsize=(10, 6))
sns.barplot(x='Group', y='Opened', hue='Personalized', data=df, ci=None) # ci=None removes confidence intervals for cleaner plot
plt.title('Email Open Rates by Group and Personalization')
plt.xlabel('Group (A/B)')
plt.ylabel('Open Rate')
plt.ylim(0, 1) # Set y-axis limits to 0-1 for open rates
plt.tight_layout()
# Save the plot to a file
output_filename = 'open_rates.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
plt.figure(figsize=(8,6))
sns.countplot(x='Group', hue='Opened', data=df)
plt.title('Number of Opened and Unopened Emails per Group')
plt.xlabel('Group (A/B)')
plt.ylabel('Count')
plt.tight_layout()
output_filename2 = 'opened_emails_count.png'
plt.savefig(output_filename2)
print(f"Plot saved to {output_filename2}")