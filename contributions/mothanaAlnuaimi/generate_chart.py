import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    df = pd.read_csv("category_revenue.csv")
    df = df.sort_values("revenue_share_pct", ascending=True)

    sns.set_theme(style="whitegrid", palette="colorblind")

    plt.figure(figsize=(10, 7))
    ax = sns.barplot(data=df, x="revenue_share_pct", y="category")

    ax.set_title("A Small Number of Categories Drives a Large Share of Marketplace Revenue", fontsize=14)
    ax.set_xlabel("Revenue Share (%)", fontsize=11)
    ax.set_ylabel("Product Category", fontsize=11)

    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", padding=4)

    sns.despine(left=False, bottom=False)
    plt.tight_layout()
    plt.savefig("chart.png", dpi=150, bbox_inches="tight")

if __name__ == "__main__":
    main()
