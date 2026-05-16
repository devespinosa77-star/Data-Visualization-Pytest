import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Visualization
def get_crypto_data():
    """Helper function to load mock crypto data"""
    return pd.DataFrame({
        "Day": [1, 2, 3, 4, 5, 6, 7],
        "Bitcoin": [40000, 42000, 41000, 45000, 44000, 46000, 48000],
        "Ethereum": [2500, 2600, 2550, 2800, 2750, 2900, 3100]
    })

# Matplotlib Line Chart
def task_1_trend_line():
    print("--- Task 1: Building a Trend Line ---")
    df = get_crypto_data()

    # Chart Bitcoin prices over the 7 days
    plt.plot(df["Day"], df["Bitcoin"], marker = 'o', color = 'orange', label = 'Bitcoin')

    # Add title and axis labels
    plt.title("Bitcoin Price Trend Over 7 Days")
    plt.xlabel("Day")
    plt.ylabel("Price (USD)")
    plt.grid(True)
    plt.legend()

    # Render the plot
    plt.show()

# Seaborn Bar Chart
def task_2_seaborn_comparison():
    print("--- Task 2: Seaborn Comparison ---")

    # Create a simple DataFrame
    portfolio_data = pd.DataFrame({
        "Portfolio": ["Portfolio A", "Portfolio B", "Portfolio C"],
        "Total Value": [10000, 15000, 8000]
    })

    # Display comparison
    sns.barplot(x = "Portfolio", y = "Total Value", data = portfolio_data, palette = "viridis")
    plt.title("Portfolio Total Value Comparison")
    plt.xlabel("Portfolio Name")
    plt.ylabel("Total Value (USD)")

    # Render the plot
    plt.show()

if __name__ == "__main__":
    task_1_trend_line()
    task_2_seaborn_comparison()