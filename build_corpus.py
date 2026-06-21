#!/usr/bin/env python3
"""
Hummingbird Vocabulary Corpus builder.
Holds curated word data in compact form and emits full-schema JSON.
Curated for UK 11+ -> pre-GCSE prep (Year 3-8), selective-school grade.
Morphology is filled ONLY where the root is genuine; otherwise null.
"""
import json, re

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

# Each family: field, pos, and a list of words.
# word tuple keys: hw, df(def), rk(intensityRank|None), cn(connotation),
#   sy(synonyms), an(antonyms), yb(yearBand), rt(root dict|None), fig(device|None)
FAMILIES = []

def fam(field, pos, words):
    FAMILIES.append({"field": field, "pos": pos, "words": words})

# ---------- EMOTION (adjectives, graduated by intensity) ----------
fam("emotion", "adjective", [
 ("content","calmly happy and satisfied",2,"positive",["satisfied","pleased"],["discontent","restless"],3,None),
 ("cheerful","noticeably happy and bright",3,"positive",["merry","jolly"],["glum","sullen"],3,None),
 ("glad","pleased about something",2,"positive",["pleased","happy"],["sorry","upset"],3,None),
 ("delighted","very pleased and happy",4,"positive",["thrilled","overjoyed"],["dismayed","disappointed"],4,None),
 ("joyful","full of joy",4,"positive",["jubilant","gleeful"],["sorrowful","mournful"],4,None),
 ("elated","extremely happy and excited",5,"positive",["overjoyed","exhilarated"],["dejected","crushed"],6,None),
 ("jubilant","triumphantly joyful",5,"positive",["exultant","rejoicing"],["despondent","downcast"],6,None),
 ("euphoric","overwhelmed by intense happiness",6,"positive",["ecstatic","rapturous"],["miserable","wretched"],7,None),
 ("gloomy","low and without hope",3,"negative",["glum","morose"],["cheerful","bright"],4,None),
 ("dejected","sad and disheartened",4,"negative",["downcast","crestfallen"],["elated","buoyant"],5,None),
 ("despondent","in low spirits from loss of hope",5,"negative",["disheartened","hopeless"],["hopeful","optimistic"],6,None),
 ("forlorn","lonely and miserable",5,"negative",["desolate","wretched"],["content","cheerful"],6,None),
 ("melancholy","thoughtfully and lingeringly sad",5,"negative",["wistful","mournful"],["jubilant","merry"],7,None),
 ("desolate","feeling utterly alone and bleak",6,"negative",["forlorn","bereft"],["joyful","comforted"],7,None),
 ("uneasy","slightly worried and unsettled",2,"negative",["anxious","apprehensive"],["relaxed","assured"],3,None),
 ("anxious","worried about what might happen",3,"negative",["nervous","fretful"],["calm","untroubled"],4,None),
 ("apprehensive","uneasy that something bad may come",4,"negative",["fearful","wary"],["confident","assured"],5,None),
 ("alarmed","suddenly frightened",4,"negative",["startled","panicked"],["calm","unfazed"],5,None),
 ("terrified","extremely afraid",5,"negative",["petrified","horrified"],["fearless","unafraid"],4,None),
 ("petrified","so frightened you cannot move",6,"negative",["paralysed","aghast"],["composed","calm"],6,None),
 ("annoyed","mildly angry and bothered",2,"negative",["irritated","irked"],["pleased","content"],3,None),
 ("indignant","angry at something unfair",4,"negative",["affronted","outraged"],["accepting","content"],6,None),
 ("furious","very angry",5,"negative",["enraged","irate"],["calm","placid"],4,None),
 ("livid","extremely and visibly angry",6,"negative",["incensed","seething"],["serene","untroubled"],7,None),
 ("startled","caught off guard with surprise",3,"neutral",["surprised","jolted"],["unsurprised","composed"],4,None),
 ("astonished","greatly surprised",4,"neutral",["amazed","astounded"],["unmoved","indifferent"],5,None),
 ("dumbfounded","so astonished you are speechless",5,"neutral",["flabbergasted","stunned"],["unimpressed","unfazed"],7,None),
 ("serene","peaceful and untroubled",4,"positive",["tranquil","placid"],["agitated","frantic"],5,None),
 ("composed","calm and in control of feelings",3,"positive",["collected","unruffled"],["flustered","frantic"],5,None),
])

# ---------- VERBS: speech ----------
fam("verb", "verb", [
 ("whispered","said very softly",None,"neutral",["murmured","breathed"],["shouted","bellowed"],3,None),
 ("murmured","said in a low, soft voice",None,"neutral",["whispered","muttered"],["yelled","shouted"],4,None),
 ("muttered","said quietly and unclearly, often crossly",None,"neutral",["mumbled","grumbled"],["announced","proclaimed"],4,None),
 ("declared","said firmly and openly",None,"neutral",["announced","proclaimed"],["whispered","muttered"],5,None),
 ("retorted","replied sharply and quickly",None,"neutral",["snapped","countered"],["agreed","conceded"],6,None),
 ("exclaimed","cried out suddenly with feeling",None,"neutral",["cried","burst out"],["whispered","murmured"],4,None),
 ("stammered","said with nervous pauses and repeats",None,"neutral",["stuttered","faltered"],["asserted","declared"],5,None),
 ("pleaded","begged earnestly",None,"neutral",["begged","implored"],["demanded","commanded"],5,None),
 ("bellowed","shouted in a loud, deep voice",None,"neutral",["roared","boomed"],["whispered","murmured"],4,None),
])

# ---------- VERBS: look ----------
fam("verb", "verb", [
 ("glanced","looked quickly",None,"neutral",["peeked","glimpsed"],["stared","gazed"],3,None),
 ("peered","looked closely and with effort",None,"neutral",["squinted","scrutinised"],["glanced","ignored"],4,None),
 ("glared","stared angrily",None,"negative",["scowled","glowered"],["beamed","smiled"],4,None),
 ("gazed","looked steadily for a long time",None,"neutral",["stared","contemplated"],["glanced","glimpsed"],4,None),
 ("scrutinised","examined very carefully",None,"neutral",["inspected","studied"],["overlooked","skimmed"],6,{"root":"scrut","prefix":None,"suffix":"ise","rootFamilyId":"scrut-examine"}),
 ("surveyed","looked over the whole of something",None,"neutral",["scanned","observed"],["ignored","neglected"],6,None),
])

# ---------- VERBS: eat ----------
fam("verb", "verb", [
 ("nibbled","ate in small, gentle bites",None,"neutral",["picked","gnawed"],["devoured","gorged"],3,None),
 ("devoured","ate hungrily and quickly",None,"neutral",["gobbled","wolfed"],["nibbled","picked"],4,None),
 ("savoured","enjoyed slowly and fully",None,"positive",["relished","appreciated"],["gulped","bolted"],5,None),
 ("gorged","ate greedily until full",None,"negative",["stuffed","glutted"],["nibbled","fasted"],6,None),
])

# ---------- ACTION & MOVEMENT ----------
fam("movement", "verb", [
 ("strode","walked with long, confident steps",None,"neutral",["marched","paced"],["shuffled","dawdled"],4,None),
 ("sauntered","walked in a slow, relaxed way",None,"neutral",["strolled","ambled"],["hurried","rushed"],5,None),
 ("trudged","walked slowly with heavy steps",None,"neutral",["plodded","lumbered"],["skipped","bounded"],4,None),
 ("ambled","walked at a leisurely pace",None,"neutral",["strolled","sauntered"],["sprinted","dashed"],5,None),
 ("sprinted","ran at full speed",None,"neutral",["raced","bolted"],["crawled","dawdled"],3,None),
 ("darted","moved quickly and suddenly",None,"neutral",["dashed","shot"],["ambled","lingered"],4,None),
 ("scurried","moved hurriedly with short steps",None,"neutral",["scampered","scuttled"],["sauntered","strolled"],4,None),
 ("crept","moved slowly and quietly",None,"neutral",["tiptoed","slunk"],["charged","stormed"],3,None),
 ("prowled","moved stealthily as if hunting",None,"negative",["stalked","lurked"],["ambled","strolled"],6,None),
 ("staggered","walked unsteadily, almost falling",None,"neutral",["lurched","reeled"],["strode","glided"],5,None),
])

# ---------- CHARACTER & PERSONALITY ----------
fam("character", "adjective", [
 ("generous","willing to give freely",None,"positive",["giving","openhanded"],["stingy","selfish"],3,None),
 ("benevolent","kind and wanting to do good",None,"positive",["kindly","charitable"],["malevolent","cruel"],6,{"root":"vol","prefix":"bene","suffix":None,"rootFamilyId":"vol-wish"}),
 ("courageous","brave in the face of danger",None,"positive",["valiant","fearless"],["cowardly","timid"],4,None),
 ("conscientious","careful to do things well and rightly",None,"positive",["diligent","meticulous"],["careless","negligent"],6,None),
 ("modest","not boastful about oneself",None,"positive",["humble","unassuming"],["arrogant","boastful"],5,None),
 ("gregarious","fond of company and sociable",None,"positive",["sociable","outgoing"],["reclusive","aloof"],7,None),
 ("compassionate","feeling and showing concern for others",None,"positive",["caring","sympathetic"],["callous","heartless"],5,None),
 ("resourceful","clever at finding ways to solve problems",None,"positive",["inventive","capable"],["helpless","inept"],5,None),
 ("arrogant","proud in an unpleasant, superior way",None,"negative",["haughty","conceited"],["humble","modest"],5,None),
 ("timid","easily frightened; lacking courage",None,"negative",["shy","fearful"],["bold","confident"],3,None),
 ("callous","unfeeling and cruel toward others",None,"negative",["heartless","unfeeling"],["compassionate","kind"],6,None),
 ("cantankerous","bad-tempered and argumentative",None,"negative",["grumpy","irritable"],["genial","amiable"],7,None),
 ("aloof","distant and unfriendly",None,"negative",["detached","standoffish"],["warm","approachable"],6,None),
 ("deceitful","behaving dishonestly to mislead",None,"negative",["dishonest","sly"],["honest","truthful"],6,None),
 ("spiteful","wanting to hurt or upset others",None,"negative",["malicious","vindictive"],["kind","gracious"],5,None),
 ("malevolent","wishing harm to others",None,"negative",["malicious","wicked"],["benevolent","kindly"],7,{"root":"vol","prefix":"male","suffix":None,"rootFamilyId":"vol-wish"}),
 ("pompous","self-important in a showy way",None,"negative",["pretentious","grandiose"],["modest","humble"],7,None),
])

# ---------- IMAGERY / figurative metalanguage (nouns to NAME devices) ----------
fam("imagery", "noun", [
 ("simile","a comparison using 'like' or 'as'",None,"neutral",["comparison"],[],4,None,"simile"),
 ("metaphor","describing one thing as if it is another",None,"neutral",["comparison"],[],5,None,"metaphor"),
 ("personification","giving human qualities to non-human things",None,"neutral",[],[],5,None,"personification"),
 ("alliteration","repeating the same starting sound in nearby words",None,"neutral",[],[],4,None,"alliteration"),
 ("onomatopoeia","a word that imitates the sound it describes",None,"neutral",[],[],5,None,"onomatopoeia"),
 ("hyperbole","deliberate, obvious exaggeration for effect",None,"neutral",["exaggeration","overstatement"],["understatement"],6,None,"hyperbole"),
 ("sibilance","repeated soft 's' or 'sh' sounds",None,"neutral",[],[],7,None,"sibilance"),
 ("oxymoron","two opposite words placed together for effect",None,"neutral",["contradiction"],[],7,None,"oxymoron"),
])

# ---------- SENSES (descriptive adjectives across the five senses) ----------
fam("sensory", "adjective", [
 ("gleaming","shining brightly with reflected light",None,"positive",["glistening","glinting"],["dull","dim"],4,None),
 ("dazzling","so bright it almost blinds",None,"positive",["blinding","radiant"],["murky","faint"],5,None),
 ("murky","dark, dim and hard to see through",None,"negative",["gloomy","cloudy"],["clear","bright"],5,None),
 ("vivid","strikingly bright and clear",None,"positive",["vibrant","brilliant"],["drab","faded"],5,None),
 ("deafening","extremely loud",None,"neutral",["thunderous","booming"],["faint","hushed"],4,None),
 ("shrill","high-pitched and piercing",None,"negative",["piercing","screeching"],["mellow","soft"],5,None),
 ("melodious","pleasant and tuneful to hear",None,"positive",["tuneful","harmonious"],["discordant","harsh"],6,None),
 ("hushed","very quiet and still",None,"neutral",["muted","subdued"],["deafening","raucous"],4,None),
 ("coarse","rough to the touch",None,"neutral",["rough","scratchy"],["smooth","silky"],4,None),
 ("clammy","unpleasantly damp and cold",None,"negative",["sticky","moist"],["dry","warm"],5,None),
 ("velvety","soft and smooth like velvet",None,"positive",["silky","plush"],["coarse","rough"],5,None),
 ("fragrant","having a sweet, pleasant smell",None,"positive",["scented","aromatic"],["pungent","foul"],4,None),
 ("pungent","sharply and strongly smelling",None,"neutral",["acrid","sharp"],["bland","odourless"],6,None),
 ("musty","smelling stale and damp",None,"negative",["stale","mouldy"],["fresh","fragrant"],6,None),
 ("savoury","pleasantly salty or full in taste",None,"positive",["flavourful","tasty"],["bland","insipid"],5,None),
 ("tangy","sharp and pleasantly sour in taste",None,"neutral",["zesty","sharp"],["bland","mild"],5,None),
])

# ---------- SETTING & ATMOSPHERE ----------
fam("setting", "adjective", [
 ("sombre","dark, gloomy and serious in mood",None,"negative",["solemn","grave"],["cheerful","lively"],6,None),
 ("foreboding","suggesting that something bad will happen",None,"negative",["ominous","menacing"],["reassuring","hopeful"],7,None),
 ("eerie","strange and frightening",None,"negative",["uncanny","sinister"],["comforting","ordinary"],5,None),
 ("oppressive","heavy and hard to bear",None,"negative",["stifling","suffocating"],["airy","liberating"],7,None),
 ("bleak","bare, cold and cheerless",None,"negative",["barren","desolate"],["lush","inviting"],6,None),
 ("idyllic","peaceful and perfect",None,"positive",["picturesque","blissful"],["bleak","dismal"],6,None),
 ("bustling","full of busy, lively activity",None,"positive",["lively","teeming"],["deserted","still"],4,None),
 ("dilapidated","run-down and falling apart",None,"negative",["ramshackle","decaying"],["pristine","restored"],6,None),
 ("tranquil","calm, peaceful and quiet",None,"positive",["serene","placid"],["chaotic","turbulent"],5,None),
])

# ---------- CONNECTIVES (cohesion / discourse markers) ----------
fam("connective", "adverb", [
 ("furthermore","in addition to what has been said",None,"neutral",["moreover","additionally"],[],6,None),
 ("moreover","as a further and important point",None,"neutral",["furthermore","besides"],[],6,None),
 ("consequently","as a result",None,"neutral",["therefore","accordingly"],[],5,None),
 ("nevertheless","in spite of that",None,"neutral",["nonetheless","however"],[],6,None),
 ("conversely","in an opposite way",None,"neutral",["contrastingly","oppositely"],[],7,None),
 ("subsequently","afterwards; following that",None,"neutral",["later","thereafter"],[],6,None),
 ("meanwhile","at the same time",None,"neutral",["simultaneously","concurrently"],[],4,None),
])

# ---------- ABSTRACT NOUNS ----------
fam("abstractNoun", "noun", [
 ("resilience","the ability to recover from difficulty",None,"positive",["toughness","grit"],["fragility","weakness"],6,None),
 ("perseverance","continuing despite difficulty",None,"positive",["persistence","determination"],["surrender","idleness"],5,None),
 ("integrity","being honest and morally upright",None,"positive",["honesty","principle"],["corruption","dishonesty"],7,None),
 ("ambition","a strong desire to achieve something",None,"neutral",["aspiration","drive"],["apathy","indifference"],5,None),
 ("prejudice","unfair opinion formed without good reason",None,"negative",["bias","intolerance"],["fairness","openness"],7,None),
 ("compassion","deep sympathy for others' suffering",None,"positive",["mercy","kindness"],["cruelty","indifference"],5,None),
 ("humility","a modest view of one's own importance",None,"positive",["modesty","meekness"],["arrogance","pride"],6,None),
 ("nostalgia","a fond longing for the past",None,"neutral",["wistfulness","yearning"],[],7,None),
 ("despair","complete loss of hope",None,"negative",["hopelessness","desolation"],["hope","optimism"],6,None),
])

# ---------- MORPHOLOGY root-family anchors (for the word-attack mode) ----------
fam("verb", "verb", [
 ("inspect","to look at closely and carefully",None,"neutral",["examine","scrutinise"],["ignore","overlook"],4,{"root":"spec","prefix":"in","suffix":None,"rootFamilyId":"spec-look"}),
 ("predict","to say what will happen before it does",None,"neutral",["foretell","forecast"],[],4,{"root":"dict","prefix":"pre","suffix":None,"rootFamilyId":"dict-say"}),
 ("export","to carry or send goods out to another country",None,"neutral",["ship","send"],["import"],5,{"root":"port","prefix":"ex","suffix":None,"rootFamilyId":"port-carry"}),
 ("inscribe","to write or carve words onto something",None,"neutral",["engrave","etch"],["erase"],6,{"root":"scrib","prefix":"in","suffix":None,"rootFamilyId":"scrib-write"}),
 ("eject","to throw or force out",None,"neutral",["expel","oust"],["admit","insert"],5,{"root":"ject","prefix":"e","suffix":None,"rootFamilyId":"ject-throw"}),
])
fam("character", "adjective", [
 ("conspicuous","clearly visible and standing out",None,"neutral",["obvious","prominent"],["inconspicuous","hidden"],6,{"root":"spec","prefix":"con","suffix":None,"rootFamilyId":"spec-look"}),
])

# ---------- assemble ----------
entries = []
seen = set()
for f in FAMILIES:
    for w in f["words"]:
        hw = w[0]
        if hw in seen:
            continue
        seen.add(hw)
        rt = w[7] if len(w) > 7 else None
        fig = w[8] if len(w) > 8 else None
        entries.append({
            "id": slug(hw),
            "headword": hw,
            "partOfSpeech": f["pos"],
            "definition": w[1],
            "tier": 2,
            "semanticField": f["field"],
            "intensityRank": w[2],
            "connotation": w[3],
            "synonyms": w[4],
            "antonyms": w[5],
            "morphology": rt if rt else {"root": None, "prefix": None, "suffix": None, "rootFamilyId": None},
            "exampleSentence": "",  # filled below
            "sourceText": None,
            "yearBand": w[6],
            "figurativeDevice": fig,
        })

# example sentences (one per headword, level-appropriate, vivid)
EX = {
 "content":"She felt content as she watched the sun set over the quiet field.",
 "cheerful":"His cheerful greeting brightened the whole classroom.",
 "glad":"I was glad to see my old friend at the gate.",
 "delighted":"The children were delighted when the snow began to fall.",
 "joyful":"A joyful cheer rose from the crowd as the team scored.",
 "elated":"She was elated to discover she had won first place.",
 "jubilant":"The jubilant supporters sang all the way home.",
 "euphoric":"Crossing the finish line left him euphoric and breathless.",
 "gloomy":"The gloomy boy sat alone, ignoring the laughter around him.",
 "dejected":"Dejected after the loss, the players trudged off the pitch.",
 "despondent":"He grew despondent when no one answered his letters.",
 "forlorn":"A forlorn puppy waited at the empty doorstep.",
 "melancholy":"A melancholy tune drifted from the old piano.",
 "desolate":"She felt desolate in the silent, abandoned house.",
 "uneasy":"An uneasy feeling crept over her as the lights flickered.",
 "anxious":"He was anxious about the results all morning.",
 "apprehensive":"The new pupil looked apprehensive on her first day.",
 "alarmed":"They were alarmed by the sudden crash downstairs.",
 "terrified":"The hikers were terrified when the storm broke overhead.",
 "petrified":"Petrified, she could not move as the shadow drew closer.",
 "annoyed":"He was annoyed that his game had been interrupted again.",
 "indignant":"She was indignant at being blamed for something she had not done.",
 "furious":"The coach was furious about the careless mistake.",
 "livid":"He was livid when he saw the broken window.",
 "startled":"A sudden noise startled the sleeping cat.",
 "astonished":"We were astonished by the magician's final trick.",
 "dumbfounded":"The answer left the whole panel dumbfounded.",
 "serene":"A serene calm settled over the moonlit lake.",
 "composed":"She stayed composed even as everyone else panicked.",
 "whispered":"He whispered the secret so no one else could hear.",
 "murmured":"She murmured a reply and turned away.",
 "muttered":"He muttered crossly under his breath.",
 "declared":"\"We will not give up,\" she declared boldly.",
 "retorted":"\"That isn't my fault!\" he retorted at once.",
 "exclaimed":"\"What a view!\" she exclaimed in wonder.",
 "stammered":"He stammered an apology, his cheeks burning.",
 "pleaded":"\"Please stay,\" she pleaded softly.",
 "bellowed":"The captain bellowed orders across the deck.",
 "glanced":"She glanced at the clock and gasped.",
 "peered":"He peered into the misty darkness of the cave.",
 "glared":"She glared at him until he looked away.",
 "gazed":"They gazed at the stars for what felt like hours.",
 "scrutinised":"The detective scrutinised every clue carefully.",
 "surveyed":"From the hill she surveyed the whole valley below.",
 "nibbled":"The mouse nibbled at the corner of the cheese.",
 "devoured":"Starving, he devoured his dinner in minutes.",
 "savoured":"She savoured every spoonful of the warm soup.",
 "gorged":"The guests gorged themselves at the feast.",
 "strode":"He strode confidently onto the stage.",
 "sauntered":"She sauntered along the beach without a care.",
 "trudged":"They trudged home through the heavy mud.",
 "ambled":"The old dog ambled slowly down the lane.",
 "sprinted":"She sprinted to catch the departing bus.",
 "darted":"A fish darted between the rocks.",
 "scurried":"The children scurried indoors as the rain began.",
 "crept":"He crept past the sleeping guard.",
 "prowled":"A fox prowled along the edge of the garden.",
 "staggered":"Dizzy from the heat, he staggered to a bench.",
 "generous":"It was generous of her to share her last sandwich.",
 "benevolent":"The benevolent old man funded the village school.",
 "courageous":"A courageous firefighter rushed into the blaze.",
 "conscientious":"She was a conscientious pupil who checked all her work.",
 "modest":"Despite winning, he remained modest about his talent.",
 "gregarious":"The gregarious puppy greeted everyone at the park.",
 "compassionate":"A compassionate nurse comforted the frightened child.",
 "resourceful":"The resourceful campers built a shelter from branches.",
 "arrogant":"His arrogant boasting annoyed the whole team.",
 "timid":"The timid kitten hid behind the curtain.",
 "callous":"It was callous of him to laugh at her misfortune.",
 "cantankerous":"The cantankerous neighbour complained about everything.",
 "aloof":"She stood aloof, refusing to join the games.",
 "deceitful":"His deceitful smile hid a dishonest plan.",
 "spiteful":"A spiteful remark left her in tears.",
 "malevolent":"The villain's malevolent grin chilled the room.",
 "pompous":"The pompous official refused to wait in line.",
 "simile":"\"As brave as a lion\" is a simile because it uses 'as'.",
 "metaphor":"\"The classroom was a zoo\" is a metaphor for chaos.",
 "personification":"\"The wind howled angrily\" gives the wind human feelings.",
 "alliteration":"\"Slippery silver salmon\" uses alliteration.",
 "onomatopoeia":"\"Buzz\" and \"crash\" are examples of onomatopoeia.",
 "hyperbole":"\"I've told you a million times\" is hyperbole.",
 "sibilance":"\"The slithering snake hissed softly\" creates sibilance.",
 "oxymoron":"\"Deafening silence\" is an oxymoron.",
 "gleaming":"The knight's gleaming armour caught the morning light.",
 "dazzling":"A dazzling firework lit up the night sky.",
 "murky":"They could not see the bottom of the murky pond.",
 "vivid":"She painted the sunset in vivid oranges and pinks.",
 "deafening":"The deafening thunder shook the windows.",
 "shrill":"A shrill whistle pierced the quiet morning.",
 "melodious":"The melodious song of the blackbird filled the garden.",
 "hushed":"The library fell into a hushed silence.",
 "coarse":"The coarse rope scratched his palms.",
 "clammy":"Her clammy hands trembled before the test.",
 "velvety":"The kitten's velvety fur was soft to stroke.",
 "fragrant":"The fragrant roses scented the whole hallway.",
 "pungent":"A pungent smell of onions filled the kitchen.",
 "musty":"The attic had a musty smell of old books.",
 "savoury":"The savoury pie smelled wonderful from the oven.",
 "tangy":"The lemonade had a refreshing, tangy taste.",
 "sombre":"A sombre mood hung over the empty church.",
 "foreboding":"Dark clouds gathered with a sense of foreboding.",
 "eerie":"An eerie glow flickered in the abandoned tower.",
 "oppressive":"The oppressive heat made every step exhausting.",
 "bleak":"The bleak moor stretched grey and empty for miles.",
 "idyllic":"They picnicked in an idyllic meadow by the stream.",
 "bustling":"The bustling market was alive with colour and noise.",
 "dilapidated":"They explored the dilapidated old farmhouse.",
 "tranquil":"The tranquil lake mirrored the evening sky.",
 "furthermore":"The plan is costly; furthermore, it may not even work.",
 "moreover":"She is talented; moreover, she works tirelessly.",
 "consequently":"He missed the bus and consequently arrived late.",
 "nevertheless":"It was raining; nevertheless, they played on.",
 "conversely":"Some thrive in cities; conversely, others prefer the countryside.",
 "subsequently":"He apologised and subsequently mended the fence.",
 "meanwhile":"She cooked dinner; meanwhile, he set the table.",
 "resilience":"Her resilience helped her recover from the setback.",
 "perseverance":"With perseverance, he finally learned to swim.",
 "integrity":"A leader of integrity always keeps their promises.",
 "ambition":"Her ambition was to become a marine biologist.",
 "prejudice":"We must challenge prejudice wherever we find it.",
 "compassion":"She showed great compassion to the lost traveller.",
 "humility":"He accepted the award with quiet humility.",
 "nostalgia":"The old song filled her with nostalgia.",
 "despair":"Lost in the fog, they were close to despair.",
 "inspect":"The officer stopped to inspect the strange package.",
 "predict":"Scientists can predict the weather using satellites.",
 "export":"The country began to export tea across the sea.",
 "inscribe":"They asked the jeweller to inscribe a name on the ring.",
 "eject":"Press this button to eject the disc.",
 "conspicuous":"His bright coat made him conspicuous in the crowd.",
}
for e in entries:
    e["exampleSentence"] = EX.get(e["headword"], "")

# build metadata + gradient grouping helper
gradients = {}
for e in entries:
    if e["intensityRank"] is not None:
        gradients.setdefault(e["semanticField"], [])

corpus = {
    "meta": {
        "name": "Hummingbird Vocabulary Corpus",
        "version": "1.0",
        "purpose": "UK 11+ to pre-GCSE vocabulary (Year 3-8), selective-school grade",
        "categories": sorted({e["semanticField"] for e in entries}),
        "yearBands": sorted({e["yearBand"] for e in entries}),
        "count": len(entries),
        "notes": "Tier 2 high-utility words. Morphology filled only where the root is genuine. sourceText left null where attribution is uncertain; populate later when a word is taught from a specific text."
    },
    "words": entries,
}

with open("/home/claude/hummingbird_vocab_corpus.json", "w", encoding="utf-8") as fp:
    json.dump(corpus, fp, ensure_ascii=False, indent=2)

# quick report
from collections import Counter
by_field = Counter(e["semanticField"] for e in entries)
by_band = Counter(e["yearBand"] for e in entries)
miss_ex = [e["headword"] for e in entries if not e["exampleSentence"]]
print("total words:", len(entries))
print("by field:", dict(sorted(by_field.items())))
print("by year band:", dict(sorted(by_band.items())))
print("missing examples:", miss_ex if miss_ex else "none")
