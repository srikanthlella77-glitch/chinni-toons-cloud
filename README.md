# chinni-toons-cloud
To run youtub chanel 

import json
import os
from datetime import date

STORIES = [
    {
        "title": "చింటు మరియు మాయా మామిడి",
        "characters": ["చింటు ఏనుగు", "బంటీ కోతి"],
        "scenes": [
            {
                "visual": "అందమైన అడవిలో చింటు నడుస్తున్నాడు",
                "dialogue": "చింటు: ఈ రోజు అడవిలో ఏమి కొత్తగా ఉంది?"
            },
            {
                "visual": "బంటీ ఒక మెరిసే మామిడిపండును చూస్తాడు",
                "dialogue": "బంటీ: చింటూ! ఇక్కడ ఒక మాయా మామిడి ఉంది!"
            },
            {
                "visual": "మామిడి చెట్టు దగ్గర ఇద్దరూ నిలబడతారు",
                "dialogue": "చింటు: మనం దీనిని అందరం పంచుకుందాం!"
            },
            {
                "visual": "ఇద్దరూ స్నేహితులతో పండు పంచుకుంటారు",
                "dialogue": "బంటీ: స్నేహితులతో పంచుకుంటే ఆనందం రెట్టింపు!"
            }
        ],
        "ending": "పంచుకోవడం మంచి అలవాటు!"
    },
    {
        "title": "సింబా మరియు చిన్న నిధి",
        "characters": ["సింబా సింహం", "మిథు కుందేలు"],
        "scenes": [
            {
                "visual": "సింబా అడవిలో ఒక పాత మ్యాప్ చూస్తాడు",
                "dialogue": "సింబా: ఈ మ్యాప్ ఎక్కడికి తీసుకెళ్తుంది?"
            },
            {
                "visual": "మిథు ఆసక్తిగా మ్యాప్ చూస్తాడు",
                "dialogue": "మిథు: మనం కలిసి వెతుకుదాం!"
            },
            {
                "visual": "వారికి పూలతో నిండిన తోట కనిపిస్తుంది",
                "dialogue": "సింబా: ఇదే మన అందమైన నిధి!"
            },
            {
                "visual": "ఇద్దరూ నవ్వుతూ తోటను చూస్తారు",
                "dialogue": "మిథు: ప్రకృతే మనకు గొప్ప బహుమతి!"
            }
        ],
        "ending": "ప్రకృతిని ప్రేమించండి!"
    }
]

def main():
    today = date.today().isoformat()
    index = date.today().toordinal() % len(STORIES)

    story = STORIES[index]
    story["date"] = today

    os.makedirs("output", exist_ok=True)

    filename = f"output/story_{today}.json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(story, file, ensure_ascii=False, indent=2)

    print("CHINNI TOONS STORY CREATED!")
    print(story["title"])
    print(filename)

if __name__ == "__main__":
    main()delete
