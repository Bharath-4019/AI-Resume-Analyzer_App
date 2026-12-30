import matplotlib.pyplot as plt



def create_skill_chart(skills):


    skill_count = len(skills)


    plt.figure(
        figsize=(8,4)
    )


    plt.bar(
        skills,
        [1]*skill_count
    )


    plt.xticks(
        rotation=45,
        ha="right"
    )


    plt.title(
        "Technical Skills"
    )


    plt.ylabel(
        "Available"
    )


    plt.tight_layout()


    return plt