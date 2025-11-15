# 💥 Marvel Comic Organizer
# Author: Ally
# Description: Demonstrates a tree data structure using Marvel comics.
# Shows parent-child relationships between Universe → Team → Character → Comic.

class Node:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)

    def display(self, level=0):
        print("    " * level + f"📁 {self.name}")
        for child in self.children:
            child.display(level + 1)

# 🌳 Build the Marvel Universe Tree
def build_marvel_tree():
    marvel = Node("Marvel Universe")

    # Avengers branch
    avengers = Node("Avengers")
    ironman = Node("Iron Man")
    ironman.add_child(Node("Extremis"))
    ironman.add_child(Node("Civil War"))
    ironman.add_child(Node("Demon in a Bottle"))

    thor = Node("Thor")
    thor.add_child(Node("Ragnarok"))
    thor.add_child(Node("The Mighty Thor"))

    avengers.add_child(ironman)
    avengers.add_child(thor)

    # X-Men branch
    xmen = Node("X-Men")
    wolverine = Node("Wolverine")
    wolverine.add_child(Node("Weapon X"))
    wolverine.add_child(Node("Old Man Logan"))

    jean = Node("Jean Grey")
    jean.add_child(Node("Phoenix Saga"))

    xmen.add_child(wolverine)
    xmen.add_child(jean)

    # Spider-Man branch
    spiderman = Node("Spider-Man")
    spiderman.add_child(Node("Homecoming"))
    spiderman.add_child(Node("Into the Spider-Verse"))
    spiderman.add_child(Node("No Way Home"))

    # Add branches to the main universe
    marvel.add_child(avengers)
    marvel.add_child(xmen)
    marvel.add_child(spiderman)

    return marvel

def main():
    print("🌟 Welcome to Ally’s Marvel Comic Organizer 🌟")
    marvel_tree = build_marvel_tree()

    while True:
        print("\n📚 MENU")
        print("1. Display Marvel Comic Tree")
        print("2. Exit Program")

        choice = input("Enter choice (1-2): ")

        if choice == "1":
            print("\n🕸️ Marvel Comic Hierarchy:\n")
            marvel_tree.display()
        elif choice == "2":
            print("\n👋 Goodbye, Ally! Keep saving the multiverse! 💫")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
