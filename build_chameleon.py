#!/usr/bin/env python3
"""
Hummingbird Vocabulary - CHAMELEON (multiple-meaning) trap words.
These are the polysemy words selective VR/comprehension papers use to trap pupils.
Built on the new `senses` schema: each word carries >=2 sense objects.
semanticField = "multiMeaning"; top-level fields mirror the PRIMARY sense (sense 0)
so existing modes still work. Merge into the master corpus (dedupe by headword).
"""
import json, re
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def sense(pos,df,sy,an,ex,cn="neutral"):
    return {"partOfSpeech":pos,"definition":df,"synonyms":sy,"antonyms":an,"exampleSentence":ex,"connotation":cn}

# word: (yearBand, [senses...])
WORDS = {
 "flag": (5, [
   sense("noun","a piece of cloth used as a symbol or signal",["banner","standard"],[],"They raised the flag at the start of the race."),
   sense("verb","to become tired and lose energy",["wilt","weaken"],["revive","strengthen"],"By mile ten the runners began to flag.","negative"),
 ]),
 "host": (5, [
   sense("noun","a person who entertains guests",["entertainer","compere"],["guest","visitor"],"As host, she welcomed everyone at the door."),
   sense("noun","a very large number of something",["multitude","throng"],["handful","few"],"A whole host of problems appeared at once."),
 ]),
 "current": (5, [
   sense("adjective","happening or existing now",["present","ongoing"],["past","former"],"The current head teacher began last year."),
   sense("noun","a flow of water, air or electricity",["flow","stream"],[],"A strong current pulled the boat downstream."),
 ]),
 "stage": (5, [
   sense("noun","a raised platform for performing",["platform","dais"],[],"The actors stepped onto the brightly lit stage."),
   sense("noun","a step or phase in a process",["phase","step"],[],"The caterpillar reached the next stage of its life."),
 ]),
 "fine": (5, [
   sense("adjective","of very high quality; excellent",["splendid","superb"],["poor","shoddy"],"They admired the fine craftsmanship of the clock.","positive"),
   sense("noun","a sum of money paid as a punishment",["penalty","charge"],[],"He paid a fine for returning the book late.","negative"),
   sense("adjective","very thin or delicate",["delicate","slender"],["thick","coarse"],"A fine thread of silk held the locket."),
 ]),
 "prone": (6, [
   sense("adjective","lying flat, face downwards",["prostrate","face-down"],["upright","supine"],"He lay prone on the grass to peer under the shed."),
   sense("adjective","likely to do or suffer from something",["liable","inclined"],["unlikely","resistant"],"She is prone to daydreaming in lessons."),
 ]),
 "pedestrian": (6, [
   sense("noun","a person who is walking",["walker","passer-by"],[],"The pedestrian waited at the crossing."),
   sense("adjective","dull and lacking imagination",["mundane","uninspired"],["exciting","original"],"His pedestrian essay listed facts but said nothing new.","negative"),
 ]),
 "conscious": (6, [
   sense("adjective","awake and aware of one's surroundings",["awake","aware"],["unconscious","insensible"],"She was still conscious after the fall."),
   sense("adjective","done on purpose; deliberate",["deliberate","intentional"],["accidental","unintentional"],"He made a conscious effort to be kinder."),
 ]),
 "novel": (6, [
   sense("noun","a long written story; a book",["story","fiction"],[],"She read the whole novel in a weekend."),
   sense("adjective","new, original and unusual",["original","innovative"],["familiar","conventional"],"They came up with a novel solution to the puzzle.","positive"),
 ]),
 "bark": (4, [
   sense("noun","the tough outer covering of a tree",["rind","casing"],[],"Rough bark protected the ancient oak."),
   sense("verb","to make the sharp sound a dog makes",["yap","woof"],[],"The dog began to bark at the postman."),
 ]),
 "spring": (4, [
   sense("noun","the season after winter",["springtime"],[],"Daffodils bloom in early spring."),
   sense("verb","to jump suddenly upwards",["leap","bound"],[],"The cat will spring onto the windowsill."),
   sense("noun","a coil of metal that bounces back",["coil"],[],"The spring in the old sofa had worn out."),
   sense("noun","a place where water rises from the ground",["source","wellspring"],[],"Cold, clear water bubbled from the mountain spring."),
 ]),
 "fair": (4, [
   sense("adjective","just and reasonable",["just","even-handed"],["unfair","biased"],"The referee made a fair decision.","positive"),
   sense("adjective","light in colour",["pale","blonde"],["dark","swarthy"],"She had fair hair and freckles."),
   sense("noun","an outdoor event with rides and stalls",["funfair","carnival"],[],"They rode the carousel at the summer fair."),
 ]),
 "light": (3, [
   sense("noun","brightness that lets us see",["glow","illumination"],["darkness","shadow"],"Sunlight poured light into the room."),
   sense("adjective","not heavy",["weightless","featherlight"],["heavy","weighty"],"The bag was light enough to lift with one hand."),
   sense("adjective","pale in colour",["pale","soft"],["dark","deep"],"She painted the wall a light blue."),
 ]),
 "trunk": (4, [
   sense("noun","the thick main stem of a tree",["stem","bole"],[],"Ivy wound around the tree trunk."),
   sense("noun","an elephant's long nose",["proboscis"],[],"The elephant lifted hay with its trunk."),
   sense("noun","a large strong box for storage",["chest","case"],[],"Old photographs lay inside the dusty trunk."),
 ]),
 "bat": (4, [
   sense("noun","a small flying mammal active at night",["flittermouse"],[],"A bat swooped through the twilight sky."),
   sense("noun","a shaped stick used to hit a ball",["club","racket"],[],"She gripped the cricket bat and waited."),
 ]),
 "wave": (4, [
   sense("noun","a raised ridge of water moving on the sea",["swell","breaker"],[],"A huge wave crashed against the rocks."),
   sense("verb","to move your hand to and fro in greeting",["gesture","signal"],[],"He waved goodbye from the train window."),
 ]),
}

entries = []
for hw,(yb,senses) in WORDS.items():
    primary = senses[0]
    entries.append({
        "id": slug(hw),
        "headword": hw,
        "partOfSpeech": primary["partOfSpeech"],
        "definition": primary["definition"],
        "tier": 2,
        "semanticField": "multiMeaning",
        "intensityRank": None,
        "connotation": primary["connotation"],
        "synonyms": primary["synonyms"],
        "antonyms": primary["antonyms"],
        "morphology": {"root":None,"prefix":None,"suffix":None,"rootFamilyId":None},
        "exampleSentence": primary["exampleSentence"],
        "sourceText": None,
        "yearBand": yb,
        "figurativeDevice": None,
        "senses": senses,
    })

corpus = {
    "meta": {
        "name": "Hummingbird Vocabulary - Chameleon (multiple-meaning) words",
        "version": "1.0",
        "purpose": "Polysemy / 'trap' words for selective 11+ VR and comprehension",
        "count": len(entries),
        "senseCount": sum(len(w["senses"]) for w in entries),
        "notes": "Each word carries >=2 senses. Detect chameleon words via senses (length>=2), not semanticField. Merge into master corpus; dedupe by headword (coarse/content already carry senses in the Year 5 file)."
    },
    "words": entries,
}
with open("hummingbird_chameleon_words.json","w",encoding="utf-8") as fp:
    json.dump(corpus, fp, ensure_ascii=False, indent=2)

from collections import Counter
print("chameleon words:", len(entries))
print("total senses:", corpus["meta"]["senseCount"])
print("senses per word:", {w["headword"]: len(w["senses"]) for w in entries})
print("by year band:", dict(sorted(Counter(w["yearBand"] for w in entries).items())))
