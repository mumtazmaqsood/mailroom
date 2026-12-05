# Mail Room Project: starting point.
# Every concept used here comes from Chapter 13, lessons 13.1 to 13.7.


def greeting(project_name: str) -> str:
    return "Welcome to the " + project_name + "!"


assert greeting("Mail Room") == "Welcome to the Mail Room!"

print(greeting("Mail Room"))
