import matplotlib.pyplot as plt



def create_category_chart(categories):


    names = []

    values = []


    for category, skills in categories.items():

        names.append(category)

        values.append(len(skills))


    plt.figure(
        figsize=(8,5)
    )


    plt.bar(
        names,
        values
    )


    plt.xticks(
        rotation=30,
        ha="right"
    )


    plt.title(
        "Resume Skill Distribution"
    )


    plt.ylabel(
        "Number of Skills"
    )


    plt.tight_layout()


    return plt