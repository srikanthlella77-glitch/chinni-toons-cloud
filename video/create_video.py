
import os
import subprocess

def create_video():
    os.makedirs("output", exist_ok=True)

    story_file = "stories/story.txt"

    if not os.path.exists(story_file):
        print("Story file not found!")
        return

    with open(story_file, "r", encoding="utf-8") as file:
        story = file.read()

    print("CHINNI TOONS VIDEO PROJECT")
    print("Telugu story loaded successfully!")
    print(story)

    print("Next: Add Telugu voice and cartoon scenes.")

if __name__ == "__main__":
    create_video()
