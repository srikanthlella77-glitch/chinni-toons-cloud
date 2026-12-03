
import asyncio
import json
import glob
import os
import edge_tts

VOICE = "te-IN-MohanNeural"

async def main():
    files = sorted(glob.glob("output/story_*.json"))

    if not files:
        print("No Telugu story found!")
        return

    with open(files[-1], "r", encoding="utf-8") as f:
        story = json.load(f)

    narration = [
        story["title"],
        "ఈ రోజు మన కథ ప్రారంభమవుతుంది.",
        *story["scenes"],
        *story["dialogues"],
        "కథలోని నీతి: " + story["moral"]
    ]

    text = "\n".join(narration)

    os.makedirs("output", exist_ok=True)

    audio_file = files[-1].replace(".json", ".mp3")

    communicate = edge_tts.Communicate(
        text,
        VOICE
    )

    await communicate.save(audio_file)

    print("CHINNI TOONS TELUGU AUDIO CREATED!")
    print(audio_file)

if __name__ == "__main__":
    asyncio.run(main())
