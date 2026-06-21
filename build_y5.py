#!/usr/bin/env python3
"""
Hummingbird Vocabulary Corpus - comprehensive YEAR 5 band (~200 words).
Even depth across all categories. Selective-school grade (11+ runway).
All entries are yearBand 5. Morphology filled ONLY where the root is genuine.
Row format:
  (field, pos, headword, definition, intensityRank|None, connotation,
   [synonyms], [antonyms], exampleSentence, rootDict|None, figurativeDevice|None)
"""
import json, re
from collections import Counter

def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def root(r,p,s,fid): return {"root":r,"prefix":p,"suffix":s,"rootFamilyId":fid}

R = []  # rows
def add(field,pos,hw,df,rk,cn,sy,an,ex,rt=None,fig=None):
    R.append((field,pos,hw,df,rk,cn,sy,an,ex,rt,fig))

# ============ EMOTION (adjectives, gradient ladders) ============
# happiness
add("emotion","adjective","content","calmly happy and satisfied",2,"positive",["satisfied","pleased"],["restless","discontent"],"She felt content sitting quietly by the warm fire.")
add("emotion","adjective","cheerful","visibly happy and bright",3,"positive",["merry","jolly"],["glum","sullen"],"His cheerful whistle echoed down the corridor.")
add("emotion","adjective","delighted","very pleased and happy",4,"positive",["thrilled","overjoyed"],["dismayed","disappointed"],"The children were delighted when the snow began to fall.")
add("emotion","adjective","joyful","full of joy",4,"positive",["gleeful","jubilant"],["sorrowful","mournful"],"A joyful cheer erupted from the crowd.")
add("emotion","adjective","gleeful","full of lively, mischievous joy",4,"positive",["joyful","exultant"],["miserable","glum"],"With a gleeful grin she unwrapped the gift.")
add("emotion","adjective","elated","extremely happy and excited",5,"positive",["overjoyed","exhilarated"],["dejected","crushed"],"He was elated to learn he had won the scholarship.")
add("emotion","adjective","jubilant","triumphantly joyful",5,"positive",["exultant","rejoicing"],["despondent","downcast"],"The jubilant team paraded the trophy around the pitch.")
# sadness
add("emotion","adjective","gloomy","low-spirited and without cheer",3,"negative",["glum","morose"],["cheerful","bright"],"The gloomy boy stared at the rain-streaked window.")
add("emotion","adjective","glum","quietly miserable and sulky",3,"negative",["sullen","morose"],["cheerful","merry"],"She sat glum and silent throughout the journey.")
add("emotion","adjective","miserable","deeply unhappy and wretched",4,"negative",["wretched","woeful"],["delighted","content"],"Soaked and cold, they trudged home feeling miserable.")
add("emotion","adjective","dejected","sad and disheartened",4,"negative",["downcast","crestfallen"],["elated","buoyant"],"Dejected after the loss, the players left the field.")
add("emotion","adjective","sorrowful","full of deep sadness",4,"negative",["mournful","grief-stricken"],["joyful","gleeful"],"A sorrowful tune drifted from the old piano.")
add("emotion","adjective","despondent","in low spirits from loss of hope",5,"negative",["disheartened","hopeless"],["hopeful","optimistic"],"He grew despondent when no reply ever came.")
add("emotion","adjective","forlorn","lonely, sad and abandoned",5,"negative",["desolate","wretched"],["content","cheerful"],"A forlorn dog waited at the empty gate.")
# fear
add("emotion","adjective","uneasy","slightly worried and unsettled",2,"negative",["anxious","apprehensive"],["relaxed","assured"],"An uneasy hush fell over the darkened hall.")
add("emotion","adjective","nervous","worried and tense",2,"negative",["jittery","on edge"],["calm","composed"],"She felt nervous as she waited to perform.")
add("emotion","adjective","anxious","worried about what might happen",3,"negative",["fretful","apprehensive"],["calm","untroubled"],"He was anxious about the results all morning.")
add("emotion","adjective","apprehensive","uneasy that something bad may come",4,"negative",["fearful","wary"],["confident","assured"],"The new pupil looked apprehensive on her first day.")
add("emotion","adjective","alarmed","suddenly frightened",4,"negative",["startled","panicked"],["calm","unfazed"],"They were alarmed by the crash from the kitchen.")
add("emotion","adjective","terrified","extremely afraid",5,"negative",["petrified","horrified"],["fearless","unafraid"],"The hikers were terrified when the storm broke overhead.")
add("emotion","adjective","petrified","so frightened you cannot move",6,"negative",["paralysed","aghast"],["composed","calm"],"Petrified, she could not move as the shadow drew near.")
# anger
add("emotion","adjective","annoyed","mildly angry and bothered",2,"negative",["irritated","irked"],["pleased","content"],"He was annoyed that his game was interrupted again.")
add("emotion","adjective","irritated","persistently bothered and impatient",2,"negative",["annoyed","exasperated"],["soothed","content"],"The constant tapping left her irritated.")
add("emotion","adjective","indignant","angry at something unfair",4,"negative",["affronted","outraged"],["accepting","content"],"She was indignant at being blamed unfairly.",root(None,"in","ant","dign-worthy"))
add("emotion","adjective","furious","very angry",5,"negative",["enraged","irate"],["calm","placid"],"The coach was furious about the careless error.")
add("emotion","adjective","enraged","filled with violent anger",5,"negative",["infuriated","incensed"],["serene","pacified"],"The enraged bull charged across the field.")
# surprise / calm
add("emotion","adjective","astonished","greatly surprised",4,"neutral",["amazed","astounded"],["unmoved","indifferent"],"We were astonished by the magician's final trick.")
add("emotion","adjective","serene","peaceful and untroubled",4,"positive",["tranquil","placid"],["agitated","frantic"],"A serene calm settled over the moonlit lake.")

# ============ VERBS: speech / look / eat / general ============
add("verb","verb","whispered","said very softly",None,"neutral",["murmured","breathed"],["shouted","bellowed"],"He whispered the secret so no one else could hear.")
add("verb","verb","murmured","said in a low, soft voice",None,"neutral",["whispered","muttered"],["yelled","shouted"],"She murmured a reply and turned away.")
add("verb","verb","muttered","said quietly and unclearly, often crossly",None,"neutral",["mumbled","grumbled"],["announced","proclaimed"],"He muttered crossly under his breath.")
add("verb","verb","mumbled","said unclearly and too quietly",None,"neutral",["muttered","mused"],["enunciated","declared"],"The shy boy mumbled his name to the teacher.")
add("verb","verb","declared","said firmly and openly",None,"neutral",["announced","proclaimed"],["whispered","muttered"],"\"We will not give up,\" she declared boldly.")
add("verb","verb","announced","made known publicly and clearly",None,"neutral",["declared","proclaimed"],["concealed","whispered"],"The head announced the winners at assembly.")
add("verb","verb","exclaimed","cried out suddenly with feeling",None,"neutral",["cried","burst out"],["whispered","murmured"],"\"What a view!\" she exclaimed in wonder.")
add("verb","verb","retorted","replied sharply and quickly",None,"neutral",["snapped","countered"],["agreed","conceded"],"\"That isn't my fault!\" he retorted at once.")
add("verb","verb","stammered","said with nervous pauses and repeats",None,"neutral",["stuttered","faltered"],["asserted","declared"],"He stammered an apology, his cheeks burning.")
add("verb","verb","pleaded","begged earnestly",None,"neutral",["begged","implored"],["demanded","commanded"],"\"Please stay,\" she pleaded softly.")
add("verb","verb","protested","objected strongly",None,"neutral",["objected","complained"],["agreed","consented"],"The pupils protested when the trip was cancelled.")
add("verb","verb","glanced","looked quickly",None,"neutral",["peeked","glimpsed"],["stared","gazed"],"She glanced at the clock and gasped.")
add("verb","verb","peered","looked closely and with effort",None,"neutral",["squinted","scrutinised"],["glanced","ignored"],"He peered into the misty darkness of the cave.")
add("verb","verb","glared","stared angrily",None,"negative",["scowled","glowered"],["beamed","smiled"],"She glared at him until he looked away.")
add("verb","verb","gazed","looked steadily for a long time",None,"neutral",["stared","contemplated"],["glanced","glimpsed"],"They gazed at the stars for hours.")
add("verb","verb","observed","watched carefully and noticed",None,"neutral",["watched","studied"],["ignored","overlooked"],"The scientist observed how the seedlings grew.",root("serv","ob",None,"serv-watch"))
add("verb","verb","scanned","looked over quickly to find something",None,"neutral",["searched","skimmed"],["pored over","studied"],"She scanned the crowd for a familiar face.")
add("verb","verb","nibbled","ate in small, gentle bites",None,"neutral",["picked","gnawed"],["devoured","gorged"],"The mouse nibbled at the corner of the cheese.")
add("verb","verb","devoured","ate hungrily and quickly",None,"neutral",["gobbled","wolfed"],["nibbled","picked"],"Starving, he devoured his dinner in minutes.")
add("verb","verb","savoured","enjoyed slowly and fully",None,"positive",["relished","appreciated"],["gulped","bolted"],"She savoured every spoonful of the warm soup.")
add("verb","verb","seized","took hold of suddenly and firmly",None,"neutral",["grabbed","grasped"],["released","dropped"],"He seized the rope just before it slipped away.")
add("verb","verb","hurled","threw with great force",None,"neutral",["flung","launched"],["caught","dropped"],"She hurled the ball across the playground.")
add("verb","verb","examined","looked at very carefully to learn about",None,"neutral",["inspected","studied"],["overlooked","ignored"],"The vet examined the injured wing gently.")
add("verb","verb","demolished","completely destroyed or knocked down",None,"neutral",["flattened","razed"],["built","constructed"],"The diggers demolished the old warehouse.")

# ============ ACTION & MOVEMENT ============
add("movement","verb","strode","walked with long, confident steps",None,"neutral",["marched","paced"],["shuffled","dawdled"],"He strode confidently onto the stage.")
add("movement","verb","sauntered","walked in a slow, relaxed way",None,"neutral",["strolled","ambled"],["hurried","rushed"],"She sauntered along the beach without a care.")
add("movement","verb","ambled","walked at a leisurely pace",None,"neutral",["strolled","sauntered"],["sprinted","dashed"],"The old dog ambled slowly down the lane.")
add("movement","verb","strolled","walked in a slow, pleasant way",None,"neutral",["sauntered","ambled"],["raced","charged"],"They strolled through the park after lunch.")
add("movement","verb","trudged","walked slowly with heavy steps",None,"neutral",["plodded","lumbered"],["skipped","bounded"],"They trudged home through the heavy mud.")
add("movement","verb","plodded","walked slowly and wearily",None,"neutral",["trudged","lumbered"],["darted","skipped"],"The tired pony plodded up the steep hill.")
add("movement","verb","marched","walked with firm, regular steps",None,"neutral",["strode","paraded"],["dawdled","shuffled"],"The soldiers marched across the square.")
add("movement","verb","shuffled","walked dragging the feet slowly",None,"neutral",["shambled","scuffed"],["strode","sprinted"],"He shuffled sleepily into the kitchen.")
add("movement","verb","sprinted","ran at full speed",None,"neutral",["raced","bolted"],["crawled","dawdled"],"She sprinted to catch the departing bus.")
add("movement","verb","darted","moved quickly and suddenly",None,"neutral",["dashed","shot"],["ambled","lingered"],"A fish darted between the rocks.")
add("movement","verb","dashed","ran quickly and urgently",None,"neutral",["sprinted","bolted"],["strolled","ambled"],"He dashed across the road as the rain fell.")
add("movement","verb","scurried","moved hurriedly with short steps",None,"neutral",["scampered","scuttled"],["sauntered","strolled"],"The children scurried indoors as the rain began.")
add("movement","verb","scampered","ran playfully with quick light steps",None,"neutral",["scurried","skipped"],["trudged","plodded"],"The puppy scampered after the bouncing ball.")
add("movement","verb","bolted","ran away suddenly and fast",None,"neutral",["fled","darted"],["lingered","ambled"],"Startled, the deer bolted into the trees.")
add("movement","verb","crept","moved slowly and quietly",None,"neutral",["tiptoed","slunk"],["charged","stormed"],"He crept past the sleeping guard.")
add("movement","verb","tiptoed","walked quietly on the toes",None,"neutral",["crept","sneaked"],["stamped","stomped"],"She tiptoed downstairs so as not to wake anyone.")
add("movement","verb","staggered","walked unsteadily, almost falling",None,"neutral",["lurched","reeled"],["strode","glided"],"Dizzy from the heat, he staggered to a bench.")
add("movement","verb","stumbled","tripped and almost fell while moving",None,"neutral",["tripped","faltered"],["glided","strode"],"She stumbled over the loose paving stone.")

# ============ CHARACTER & PERSONALITY (adjectives) ============
add("character","adjective","generous","willing to give freely",None,"positive",["giving","openhanded"],["stingy","selfish"],"It was generous of her to share her last sandwich.")
add("character","adjective","courageous","brave in the face of danger",None,"positive",["valiant","fearless"],["cowardly","timid"],"A courageous firefighter rushed into the blaze.",root("cour",None,None,"cor-heart"))
add("character","adjective","honest","truthful and sincere",None,"positive",["truthful","sincere"],["deceitful","dishonest"],"She gave an honest answer even though it was hard.")
add("character","adjective","loyal","faithful and dependable",None,"positive",["faithful","devoted"],["treacherous","disloyal"],"A loyal friend stood by him through everything.")
add("character","adjective","modest","not boastful about oneself",None,"positive",["humble","unassuming"],["arrogant","boastful"],"Despite winning, he remained modest about his talent.")
add("character","adjective","humble","having a modest view of oneself",None,"positive",["modest","unpretentious"],["arrogant","proud"],"The humble champion thanked everyone but herself.")
add("character","adjective","patient","able to wait calmly without complaint",None,"positive",["tolerant","composed"],["impatient","restless"],"The patient teacher explained it a third time.")
add("character","adjective","gentle","kind, mild and careful",None,"positive",["tender","mild"],["harsh","rough"],"With a gentle touch she calmed the frightened bird.")
add("character","adjective","considerate","thoughtful about others' feelings",None,"positive",["thoughtful","caring"],["thoughtless","selfish"],"It was considerate of him to keep the noise down.")
add("character","adjective","determined","firmly decided to do something",None,"positive",["resolute","steadfast"],["irresolute","wavering"],"She was determined to finish the race.")
add("character","adjective","curious","eager to learn or know",None,"positive",["inquisitive","intrigued"],["indifferent","uninterested"],"The curious child asked question after question.")
add("character","adjective","diligent","hardworking and careful",None,"positive",["industrious","conscientious"],["lazy","careless"],"A diligent pupil, she checked every answer twice.")
add("character","adjective","resourceful","clever at solving problems",None,"positive",["inventive","capable"],["helpless","inept"],"The resourceful campers built a shelter from branches.")
add("character","adjective","compassionate","feeling concern for others' suffering",None,"positive",["caring","sympathetic"],["callous","heartless"],"A compassionate nurse comforted the frightened child.",root("pass","com","ate","pass-feel"))
add("character","adjective","arrogant","proud in an unpleasant, superior way",None,"negative",["haughty","conceited"],["humble","modest"],"His arrogant boasting annoyed the whole team.")
add("character","adjective","selfish","caring only about oneself",None,"negative",["self-centred","greedy"],["generous","selfless"],"It was selfish of him to take the last seat.")
add("character","adjective","timid","easily frightened; lacking courage",None,"negative",["shy","fearful"],["bold","confident"],"The timid kitten hid behind the curtain.")
add("character","adjective","stubborn","refusing to change one's mind",None,"negative",["obstinate","headstrong"],["flexible","yielding"],"The stubborn mule refused to move an inch.")
add("character","adjective","spiteful","wanting to hurt or upset others",None,"negative",["malicious","vindictive"],["kind","gracious"],"A spiteful remark left her in tears.")
add("character","adjective","cruel","deliberately causing pain",None,"negative",["heartless","brutal"],["kind","merciful"],"It was cruel to leave the dog out in the storm.")
add("character","adjective","deceitful","behaving dishonestly to mislead",None,"negative",["dishonest","sly"],["honest","truthful"],"His deceitful smile hid a dishonest plan.")
add("character","adjective","cowardly","lacking courage; easily scared",None,"negative",["fearful","spineless"],["brave","valiant"],"It was cowardly to run and leave his friend behind.")
add("character","adjective","boastful","proudly bragging about oneself",None,"negative",["bragging","vain"],["modest","humble"],"His boastful stories grew taller each time.")
add("character","adjective","greedy","wanting far more than is fair",None,"negative",["grasping","insatiable"],["generous","content"],"The greedy gull snatched every last chip.")
add("character","adjective","jealous","resentful of what others have",None,"negative",["envious","resentful"],["content","gracious"],"She felt jealous of her cousin's new bicycle.")
add("character","adjective","sly","cunning and secretive",None,"negative",["cunning","crafty"],["honest","straightforward"],"With a sly grin he hid the missing key.")

# ============ IMAGERY / figurative metalanguage ============
add("imagery","noun","simile","a comparison using 'like' or 'as'",None,"neutral",["comparison"],[],"\"As brave as a lion\" is a simile.",None,"simile")
add("imagery","noun","metaphor","describing one thing as if it is another",None,"neutral",["comparison"],[],"\"The classroom was a zoo\" is a metaphor.",None,"metaphor")
add("imagery","noun","personification","giving human qualities to non-human things",None,"neutral",[],[],"\"The wind howled angrily\" personifies the wind.",None,"personification")
add("imagery","noun","alliteration","repeating the same starting sound nearby",None,"neutral",[],[],"\"Slippery silver salmon\" uses alliteration.",None,"alliteration")
add("imagery","noun","onomatopoeia","a word that imitates a sound",None,"neutral",[],[],"\"Buzz\" and \"crash\" are onomatopoeia.",None,"onomatopoeia")
add("imagery","noun","hyperbole","deliberate, obvious exaggeration",None,"neutral",["exaggeration","overstatement"],["understatement"],"\"I've told you a million times\" is hyperbole.",None,"hyperbole")
add("imagery","noun","idiom","a phrase whose meaning isn't literal",None,"neutral",["expression","saying"],[],"\"It's raining cats and dogs\" is an idiom.",None,"idiom")
add("imagery","noun","repetition","repeating words or phrases for effect",None,"neutral",[],[],"\"Never, never, never give up\" uses repetition.",None,"repetition")
add("imagery","noun","imagery","language that creates vivid pictures",None,"neutral",["description","word-picture"],[],"Strong imagery made the forest seem alive.",None,"imagery")
add("imagery","noun","symbolism","using something to stand for an idea",None,"neutral",["symbol"],[],"The wilting rose is symbolism for fading hope.",None,"symbolism")
add("imagery","noun","oxymoron","two opposite words placed together",None,"neutral",["contradiction"],[],"\"Deafening silence\" is an oxymoron.",None,"oxymoron")
add("imagery","noun","pun","a joke playing on words' meanings",None,"neutral",["wordplay"],[],"\"Time flies like an arrow\" hides a playful pun.",None,"pun")
add("imagery","noun","rhyme","matching end sounds in words",None,"neutral",[],[],"\"Cat\" and \"hat\" rhyme.",None,"rhyme")
add("imagery","noun","rhythm","the beat or pattern of sounds",None,"neutral",["beat","cadence"],[],"The poem's steady rhythm felt like marching feet.",None,"rhythm")

# ============ SENSES (adjectives across five senses) ============
add("sensory","adjective","gleaming","shining brightly with reflected light",None,"positive",["glistening","glinting"],["dull","dim"],"The knight's gleaming armour caught the morning light.")
add("sensory","adjective","glistening","sparkling with wetness or light",None,"positive",["shimmering","glittering"],["dull","matte"],"Dew lay glistening on the spider's web.")
add("sensory","adjective","dazzling","so bright it almost blinds",None,"positive",["blinding","radiant"],["murky","faint"],"A dazzling firework lit up the night sky.")
add("sensory","adjective","vivid","strikingly bright and clear",None,"positive",["vibrant","brilliant"],["drab","faded"],"She painted the sunset in vivid oranges and pinks.")
add("sensory","adjective","radiant","glowing brightly and warmly",None,"positive",["luminous","beaming"],["dim","dull"],"Her radiant smile lit up the room.")
add("sensory","adjective","murky","dark, dim and hard to see through",None,"negative",["gloomy","cloudy"],["clear","bright"],"They could not see the bottom of the murky pond.")
add("sensory","adjective","drab","dull and lacking colour",None,"negative",["dreary","colourless"],["vivid","bright"],"The drab grey walls made the office feel sad.")
add("sensory","adjective","deafening","extremely loud",None,"neutral",["thunderous","booming"],["faint","hushed"],"The deafening thunder shook the windows.")
add("sensory","adjective","shrill","high-pitched and piercing",None,"negative",["piercing","screeching"],["mellow","soft"],"A shrill whistle pierced the quiet morning.")
add("sensory","adjective","melodious","pleasant and tuneful to hear",None,"positive",["tuneful","harmonious"],["discordant","harsh"],"The melodious song of the blackbird filled the garden.")
add("sensory","adjective","hushed","very quiet and still",None,"neutral",["muted","subdued"],["deafening","raucous"],"The library fell into a hushed silence.")
add("sensory","adjective","faint","weak and barely noticeable",None,"neutral",["feeble","slight"],["loud","strong"],"A faint smell of smoke drifted on the breeze.")
add("sensory","adjective","thunderous","very loud, like thunder",None,"neutral",["booming","roaring"],["faint","hushed"],"Thunderous applause filled the great hall.")
add("sensory","adjective","coarse","rough to the touch",None,"neutral",["rough","scratchy"],["smooth","silky"],"The coarse rope scratched his palms.")
add("sensory","adjective","silky","smooth and soft like silk",None,"positive",["smooth","sleek"],["coarse","rough"],"The horse's silky mane gleamed in the sun.")
add("sensory","adjective","clammy","unpleasantly damp and cold",None,"negative",["sticky","moist"],["dry","warm"],"Her clammy hands trembled before the test.")
add("sensory","adjective","velvety","soft and smooth like velvet",None,"positive",["plush","downy"],["coarse","rough"],"The kitten's velvety fur was soft to stroke.")
add("sensory","adjective","brittle","hard but easily broken",None,"neutral",["fragile","crumbly"],["flexible","tough"],"The brittle autumn leaves crunched underfoot.")
add("sensory","adjective","jagged","sharp and uneven",None,"neutral",["serrated","ragged"],["smooth","even"],"Jagged rocks lined the foot of the cliff.")
add("sensory","adjective","fragrant","having a sweet, pleasant smell",None,"positive",["scented","aromatic"],["pungent","foul"],"The fragrant roses scented the whole hallway.")
add("sensory","adjective","pungent","sharply and strongly smelling",None,"neutral",["acrid","sharp"],["bland","odourless"],"A pungent smell of onions filled the kitchen.")
add("sensory","adjective","musty","smelling stale and damp",None,"negative",["stale","mouldy"],["fresh","fragrant"],"The attic had a musty smell of old books.")
add("sensory","adjective","savoury","pleasantly salty or full in taste",None,"positive",["flavourful","tasty"],["bland","insipid"],"The savoury pie smelled wonderful from the oven.")
add("sensory","adjective","tangy","sharp and pleasantly sour in taste",None,"neutral",["zesty","sharp"],["bland","mild"],"The lemonade had a refreshing, tangy taste.")
add("sensory","adjective","bitter","sharp and unpleasant in taste",None,"negative",["sour","acrid"],["sweet","sugary"],"The medicine left a bitter taste on her tongue.")
add("sensory","adjective","bland","dull and lacking flavour",None,"negative",["tasteless","insipid"],["tasty","flavourful"],"Without salt the soup tasted bland.")

# ============ SETTING & ATMOSPHERE ============
add("setting","adjective","sombre","dark, gloomy and serious in mood",None,"negative",["solemn","grave"],["cheerful","lively"],"A sombre mood hung over the empty church.")
add("setting","adjective","foreboding","suggesting something bad will happen",None,"negative",["ominous","menacing"],["reassuring","hopeful"],"Dark clouds gathered with a sense of foreboding.")
add("setting","adjective","eerie","strange and frightening",None,"negative",["uncanny","sinister"],["comforting","ordinary"],"An eerie glow flickered in the abandoned tower.")
add("setting","adjective","oppressive","heavy and hard to bear",None,"negative",["stifling","suffocating"],["airy","liberating"],"The oppressive heat made every step exhausting.")
add("setting","adjective","bleak","bare, cold and cheerless",None,"negative",["barren","desolate"],["lush","inviting"],"The bleak moor stretched grey and empty for miles.")
add("setting","adjective","desolate","empty, lonely and abandoned",None,"negative",["barren","forsaken"],["bustling","thriving"],"Only the wind moved across the desolate plain.")
add("setting","adjective","idyllic","peaceful and perfect",None,"positive",["picturesque","blissful"],["bleak","dismal"],"They picnicked in an idyllic meadow by the stream.")
add("setting","adjective","bustling","full of busy, lively activity",None,"positive",["lively","teeming"],["deserted","still"],"The bustling market was alive with colour and noise.")
add("setting","adjective","dilapidated","run-down and falling apart",None,"negative",["ramshackle","decaying"],["pristine","restored"],"They explored the dilapidated old farmhouse.")
add("setting","adjective","tranquil","calm, peaceful and quiet",None,"positive",["serene","placid"],["chaotic","turbulent"],"The tranquil lake mirrored the evening sky.")
add("setting","adjective","dreary","dull, bleak and depressing",None,"negative",["dismal","gloomy"],["bright","cheerful"],"It was a dreary, grey afternoon of endless rain.")
add("setting","adjective","picturesque","charmingly pretty, like a picture",None,"positive",["scenic","quaint"],["ugly","drab"],"The picturesque village nestled among green hills.")
add("setting","adjective","ramshackle","badly built and likely to collapse",None,"negative",["rickety","dilapidated"],["sturdy","solid"],"A ramshackle hut leaned against the hillside.")
add("setting","adjective","sprawling","spreading out widely and untidily",None,"neutral",["expansive","rambling"],["compact","tidy"],"The sprawling city stretched to the horizon.")
add("setting","adjective","secluded","quiet, private and hidden away",None,"positive",["isolated","tucked-away"],["exposed","public"],"They found a secluded cove behind the rocks.")
add("setting","adjective","menacing","threatening and dangerous",None,"negative",["threatening","sinister"],["harmless","friendly"],"A menacing shadow loomed across the alley.")
add("setting","adjective","ominous","giving a feeling that trouble is coming",None,"negative",["foreboding","threatening"],["promising","reassuring"],"An ominous silence settled before the storm.")
add("setting","adjective","majestic","grand, dignified and impressive",None,"positive",["grand","stately"],["humble","modest"],"The majestic mountains towered above the valley.")
add("setting","adjective","quaint","attractively old-fashioned",None,"positive",["charming","picturesque"],["modern","ordinary"],"The quaint little shop sold handmade sweets.")
add("setting","adjective","derelict","abandoned and in ruins",None,"negative",["deserted","dilapidated"],["maintained","inhabited"],"Ivy crept over the derelict railway station.")
add("setting","adjective","shadowy","full of shadows; dim and unclear",None,"negative",["dim","murky"],["bright","sunlit"],"A shadowy figure waited at the end of the lane.")
add("setting","adjective","cavernous","like a cavern; vast, deep and echoing",None,"neutral",["vast","yawning"],["cramped","tiny"],"Their footsteps echoed in the cavernous hall.")

# ============ CONNECTIVES ============
add("connective","adverb","furthermore","in addition to what has been said",None,"neutral",["moreover","additionally"],[],"The plan is costly; furthermore, it may not work.")
add("connective","adverb","moreover","as a further, important point",None,"neutral",["furthermore","besides"],[],"She is talented; moreover, she works tirelessly.")
add("connective","adverb","consequently","as a result",None,"neutral",["therefore","accordingly"],[],"He missed the bus and consequently arrived late.")
add("connective","adverb","therefore","for that reason",None,"neutral",["thus","hence"],[],"The bridge was closed; therefore, we turned back.")
add("connective","adverb","however","despite that; on the other hand",None,"neutral",["nevertheless","yet"],[],"It was raining; however, they played on.")
add("connective","adverb","nevertheless","in spite of that",None,"neutral",["nonetheless","however"],[],"The task was hard; nevertheless, she finished it.")
add("connective","adverb","nonetheless","despite what has just been said",None,"neutral",["nevertheless","however"],[],"He was tired; nonetheless, he kept walking.")
add("connective","adverb","conversely","in an opposite way",None,"neutral",["contrastingly","oppositely"],[],"Some thrive in cities; conversely, others prefer the countryside.")
add("connective","adverb","subsequently","afterwards; following that",None,"neutral",["later","thereafter"],[],"He apologised and subsequently mended the fence.")
add("connective","adverb","meanwhile","at the same time",None,"neutral",["simultaneously","concurrently"],[],"She cooked dinner; meanwhile, he set the table.")
add("connective","adverb","additionally","as an extra point",None,"neutral",["also","besides"],[],"Additionally, the museum is free on Sundays.")
add("connective","conjunction","although","in spite of the fact that",None,"neutral",["though","even though"],[],"Although it was late, they kept reading.")
add("connective","preposition","despite","without being affected by",None,"neutral",["in spite of","notwithstanding"],[],"Despite the cold, the garden was full of visitors.")
add("connective","conjunction","whereas","in contrast to the fact that",None,"neutral",["while","but"],[],"Tom loves maths, whereas his sister prefers art.")

# ============ ABSTRACT NOUNS ============
add("abstractNoun","noun","resilience","the ability to recover from difficulty",None,"positive",["toughness","grit"],["fragility","weakness"],"Her resilience helped her recover from the setback.")
add("abstractNoun","noun","perseverance","continuing despite difficulty",None,"positive",["persistence","determination"],["surrender","idleness"],"With perseverance, he finally learned to swim.")
add("abstractNoun","noun","integrity","being honest and morally upright",None,"positive",["honesty","principle"],["corruption","dishonesty"],"A leader of integrity always keeps their promises.")
add("abstractNoun","noun","ambition","a strong desire to achieve something",None,"neutral",["aspiration","drive"],["apathy","indifference"],"Her ambition was to become a marine biologist.")
add("abstractNoun","noun","prejudice","unfair opinion formed without reason",None,"negative",["bias","intolerance"],["fairness","openness"],"We must challenge prejudice wherever we find it.")
add("abstractNoun","noun","compassion","deep sympathy for others' suffering",None,"positive",["mercy","kindness"],["cruelty","indifference"],"She showed great compassion to the lost traveller.",root("pass","com",None,"pass-feel"))
add("abstractNoun","noun","humility","a modest view of one's importance",None,"positive",["modesty","meekness"],["arrogance","pride"],"He accepted the award with quiet humility.")
add("abstractNoun","noun","nostalgia","a fond longing for the past",None,"neutral",["wistfulness","yearning"],[],"The old song filled her with nostalgia.")
add("abstractNoun","noun","despair","complete loss of hope",None,"negative",["hopelessness","desolation"],["hope","optimism"],"Lost in the fog, they were close to despair.")
add("abstractNoun","noun","courage","the ability to face fear or danger",None,"positive",["bravery","valour"],["cowardice","timidity"],"It took courage to admit she was wrong.",root("cour",None,None,"cor-heart"))
add("abstractNoun","noun","loyalty","faithful support for someone",None,"positive",["faithfulness","devotion"],["betrayal","treachery"],"His loyalty to his friends never wavered.")
add("abstractNoun","noun","curiosity","a strong desire to learn or know",None,"positive",["inquisitiveness","interest"],["indifference","apathy"],"Curiosity led her to open the dusty old book.")
add("abstractNoun","noun","determination","firmness of purpose",None,"positive",["resolve","tenacity"],["hesitation","irresolution"],"Sheer determination carried him over the finish line.")
add("abstractNoun","noun","generosity","willingness to give freely",None,"positive",["kindness","openhandedness"],["meanness","selfishness"],"Their generosity fed the whole village.")
add("abstractNoun","noun","jealousy","resentment of what others have",None,"negative",["envy","resentment"],["contentment","goodwill"],"Jealousy crept in when her friend won the prize.")
add("abstractNoun","noun","betrayal","breaking the trust of someone",None,"negative",["treachery","disloyalty"],["loyalty","faithfulness"],"He never forgot the betrayal of his closest ally.")
add("abstractNoun","noun","triumph","a great victory or achievement",None,"positive",["victory","success"],["defeat","failure"],"The rescue was a triumph against the odds.")
add("abstractNoun","noun","sorrow","deep sadness or grief",None,"negative",["grief","misery"],["joy","delight"],"A wave of sorrow swept over the mourners.")
add("abstractNoun","noun","freedom","the state of being free",None,"positive",["liberty","independence"],["captivity","oppression"],"The freed bird soared, drunk on its new freedom.")
add("abstractNoun","noun","justice","fair treatment and what is right",None,"positive",["fairness","equity"],["injustice","unfairness"],"They fought for justice for the wronged family.")
add("abstractNoun","noun","wisdom","good sense gained from experience",None,"positive",["insight","sagacity"],["foolishness","folly"],"With age came the wisdom to stay calm.")
add("abstractNoun","noun","patience","calm endurance of waiting or trouble",None,"positive",["tolerance","forbearance"],["impatience","haste"],"It took patience to untangle the knotted string.")
add("abstractNoun","noun","gratitude","a feeling of thankfulness",None,"positive",["thankfulness","appreciation"],["ingratitude","resentment"],"She wrote a note of gratitude to her teacher.")
add("abstractNoun","noun","kindness","the quality of being friendly and caring",None,"positive",["compassion","warmth"],["cruelty","malice"],"A small act of kindness brightened his whole day.")

# words that ALSO carry a second meaning (chameleon words living in a normal field)
SENSES_EXTRA = {
 "coarse": [
   {"partOfSpeech":"adjective","definition":"rough or loose in texture","synonyms":["rough","scratchy"],"antonyms":["smooth","fine"],"exampleSentence":"The coarse rope scratched his palms.","connotation":"neutral"},
   {"partOfSpeech":"adjective","definition":"rude, crude or vulgar","synonyms":["crude","uncouth"],"antonyms":["polite","refined"],"exampleSentence":"His coarse manners shocked the dinner guests.","connotation":"negative"},
 ],
 "content": [
   {"partOfSpeech":"adjective","definition":"calmly happy and satisfied","synonyms":["satisfied","pleased"],"antonyms":["restless","discontent"],"exampleSentence":"She felt content sitting quietly by the warm fire.","connotation":"positive"},
   {"partOfSpeech":"noun","definition":"what is contained in something; the subject matter","synonyms":["substance","material"],"antonyms":[],"exampleSentence":"The content of the letter surprised everyone.","connotation":"neutral"},
 ],
}

# ============ assemble ============
entries = []
seen = set()
for (field,pos,hw,df,rk,cn,sy,an,ex,rt,fig) in R:
    if hw in seen:
        raise SystemExit(f"DUPLICATE headword: {hw}")
    seen.add(hw)
    entries.append({
        "id": slug(hw),
        "headword": hw,
        "partOfSpeech": pos,
        "definition": df,
        "tier": 2,
        "semanticField": field,
        "intensityRank": rk,
        "connotation": cn,
        "synonyms": sy,
        "antonyms": an,
        "morphology": rt if rt else {"root":None,"prefix":None,"suffix":None,"rootFamilyId":None},
        "exampleSentence": ex,
        "sourceText": None,
        "yearBand": 5,
        "figurativeDevice": fig,
        "senses": SENSES_EXTRA.get(hw),
    })

corpus = {
    "meta": {
        "name": "Hummingbird Vocabulary Corpus - Year 5",
        "version": "1.0",
        "yearBand": 5,
        "purpose": "Comprehensive Year 5 band for 11+ preparation (selective-school grade)",
        "categories": sorted({e["semanticField"] for e in entries}),
        "count": len(entries),
        "notes": "Tier 2 high-utility words, even depth across categories. Morphology filled only where the root is genuine. sourceText left null where attribution is uncertain."
    },
    "words": entries,
}
with open("hummingbird_vocab_y5.json","w",encoding="utf-8") as fp:
    json.dump(corpus, fp, ensure_ascii=False, indent=2)

# report + validation
by_field = Counter(e["semanticField"] for e in entries)
miss_ex = [e["headword"] for e in entries if not e["exampleSentence"]]
bad_conn = [e["headword"] for e in entries if e["connotation"] not in ("positive","neutral","negative")]
print("TOTAL:", len(entries))
print("by field:", dict(sorted(by_field.items())))
print("missing examples:", miss_ex or "none")
print("bad connotation:", bad_conn or "none")
# gradient check: emotion families ordered
grad = [e for e in entries if e["intensityRank"] is not None]
print("graded words (with intensityRank):", len(grad))
