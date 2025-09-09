import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(df):
    plt.figure(figsize=(10,5))
    sns.lineplot(x="Date", y="Sales", data=df)
    plt.title("Sales Over Time")
    plt.show()
