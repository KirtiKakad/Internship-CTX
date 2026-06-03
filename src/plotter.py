import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

def bar_plot(data, x, y, title):

    plt.figure(figsize=(10,6))

    sns.barplot(data=data, x=x, y=y)

    plt.title(title)

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()


def box_plot(data, x, y, title):

    plt.figure(figsize=(10,6))

    sns.boxplot(data=data, x=x, y=y)

    plt.title(title)

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()