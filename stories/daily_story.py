
import json
import os
from datetime import date

stories = [
    {
        "title": "చింటు మరియు మాయా మామిడి",
        "characters": ["చింటు ఏనుగు", "బంటీ కోతి"],
        "scenes": [
            "చింటు అడవిలో నడుస్తున్నాడు.",
            "బంటీకి ఒక మాయా మామిడి కనిపించింది.",
            "ఇద్దరూ మామిడిని పంచుకున్నారు.",
            "అడవిలో అందరూ సంతోషంగా నవ్వారు."
        ],
        "dialogues": [
            "చింటు: బంటీ! ఏమి చూస్తున్నావు?",
            "బంటీ: ఇక్కడ మాయా మామిడి ఉంది!",
            "చింటు: మన స్నేహితులతో పంచుకుందాం!",
            "బంటీ: పంచుకోవడమే నిజమైన ఆనందం!"
        ],
        "moral": "పంచుకోవడం మంచి అలవాటు."
    }
]

def main():
    today = date.today().isoformat()
    story = stories[0].copy()
    story["date"] = today

    os.makedirs("output", exist_ok=True)

    filename = f"output/story_{today}.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(story, file, ensure_ascii=False, indent=2)

    print("CHINNI TOONS STORY CREATED!")
    print(filename)

if __name__ == "__main__":
    main()
