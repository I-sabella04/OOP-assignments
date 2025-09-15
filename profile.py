class Profile:
    def __init__(self, name, favourite_language, hobby, tech_stack, github_username, fun_fact):
        self.name = name
        self.favourite_language = favourite_language
        self.hobby = hobby
        self.tech_stack = tech_stack
        self.github_username = github_username
        self.fun_fact = fun_fact

    def introduce(self):
        print(f"Hi, I am {self.name}. I love {self.favourite_language} and my hobby is {self.hobby}")
        print(f"Fun fact about me: {self.fun_fact}\n")

    def show_tech_stack(self):
        print(f"{self.name}'s Tech stack:")
        for tool in self.tech_stack:
           print(f" - {tool}")
        print()

    def github_link(self):
        return f"https://github.com/{self.github_username}"


if __name__ == "__main__":
    my_profile = Profile(
        name="Isabella Nafuna",
        favourite_language="python",
        hobby="Singing",
        tech_stack=["python", "Django", "Git", "Docker"],
        github_username="Isabella",
        fun_fact="I can sleep all day and still feel tired. "
    )

    my_profile.introduce()
    my_profile.show_tech_stack()
    print("Github Profile", my_profile.github_link())
