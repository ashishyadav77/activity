file = open("git_github.txt", "w")

content = """
Git is a version control system used to track changes in source code.
GitHub is an online platform used to store Git repositories.
Developers use GitHub for collaboration and project management.
Git helps in maintaining code history and teamwork.
"""

file.write(content)
file.close()

print("File created successfully")