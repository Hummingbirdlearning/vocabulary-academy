#!/usr/bin/env python3
"""
Hummingbird Morphology dataset - roots, prefixes, suffixes for 11+ word-attack skills.
Comprehensive (~32 root families) with member words kept within Year 5 reach.
Word breakdowns are accurate; each shows how the root's meaning surfaces in the word.
Links to the vocabulary corpus via rootFamilyId (shared ids like spec-look, port-carry...).
"""
import json

def w(word, breakdown, meaning, yb=5):
    return {"word": word, "breakdown": breakdown, "meaning": meaning, "yearBand": yb}

ROOTS = [
 # ---- LATIN ----
 {"id":"spec-look","root":"spec / spect","meaning":"look, see","origin":"Latin","childGloss":"to look or watch","words":[
    w("inspect","in (into) + spect (look)","to look closely into something"),
    w("spectator","spect (look) + ator (person)","a person who looks on / watches"),
    w("spectacles","spect (look) + cles","glasses you look through",4),
    w("inspector","in (into) + spect (look) + or (person)","someone whose job is to look closely"),
    w("respect","re (back) + spect (look)","to look up to someone")]},
 {"id":"port-carry","root":"port","meaning":"carry","origin":"Latin","childGloss":"to carry","words":[
    w("import","im (in) + port (carry)","to carry goods into a country"),
    w("export","ex (out) + port (carry)","to carry goods out to another country"),
    w("transport","trans (across) + port (carry)","to carry across from place to place",4),
    w("portable","port (carry) + able","able to be carried"),
    w("porter","port (carry) + er (person)","a person who carries luggage")]},
 {"id":"dict-say","root":"dict","meaning":"say, speak","origin":"Latin","childGloss":"to say or speak","words":[
    w("predict","pre (before) + dict (say)","to say what will happen before it does"),
    w("dictate","dict (say) + ate","to say words aloud for someone to write"),
    w("dictionary","dict (say) + ionary","a book that says what words mean",4),
    w("contradict","contra (against) + dict (say)","to say the opposite"),
    w("verdict","ver (truth) + dict (say)","a decision that says the truth in court")]},
 {"id":"scrib-write","root":"scrib / script","meaning":"write","origin":"Latin","childGloss":"to write","words":[
    w("describe","de (down) + scribe (write)","to write or say what something is like",4),
    w("scribble","scrib (write) + ble","to write quickly and messily",4),
    w("script","script (write)","the written words of a play or film"),
    w("scribe","scrib (write)","a person who writes things by hand"),
    w("postscript","post (after) + script (write)","a note written after a letter (P.S.)")]},
 {"id":"ject-throw","root":"ject","meaning":"throw","origin":"Latin","childGloss":"to throw","words":[
    w("eject","e (out) + ject (throw)","to throw or force out"),
    w("inject","in (into) + ject (throw)","to force liquid into the body"),
    w("reject","re (back) + ject (throw)","to throw back; to refuse"),
    w("project","pro (forward) + ject (throw)","to throw an image forward onto a screen",4),
    w("subject","sub (under) + ject (throw)","a topic put under study")]},
 {"id":"rupt-break","root":"rupt","meaning":"break","origin":"Latin","childGloss":"to break","words":[
    w("erupt","e (out) + rupt (break)","to break out suddenly, like a volcano"),
    w("interrupt","inter (between) + rupt (break)","to break in between someone speaking",4),
    w("disrupt","dis (apart) + rupt (break)","to break up or disturb something"),
    w("rupture","rupt (break) + ure","a break or burst"),
    w("abrupt","ab (off) + rupt (break)","sudden, as if broken off")]},
 {"id":"tract-pull","root":"tract","meaning":"pull, drag","origin":"Latin","childGloss":"to pull or drag","words":[
    w("tractor","tract (pull) + or","a machine that pulls heavy loads",4),
    w("attract","at (toward) + tract (pull)","to pull toward you"),
    w("extract","ex (out) + tract (pull)","to pull out"),
    w("subtract","sub (away) + tract (pull)","to take away in maths",4),
    w("distract","dis (away) + tract (pull)","to pull someone's attention away")]},
 {"id":"struct-build","root":"struct","meaning":"build","origin":"Latin","childGloss":"to build","words":[
    w("construct","con (together) + struct (build)","to build by putting parts together"),
    w("structure","struct (build) + ure","something that has been built"),
    w("instruct","in (into) + struct (build)","to build knowledge into someone; to teach"),
    w("destruction","de (down) + struct (build) + ion","the act of breaking down what was built"),
    w("reconstruct","re (again) + con + struct (build)","to build again")]},
 {"id":"vis-see","root":"vis / vid","meaning":"see","origin":"Latin","childGloss":"to see","words":[
    w("visible","vis (see) + ible","able to be seen"),
    w("vision","vis (see) + ion","the power of seeing"),
    w("visit","vis (see)","to go and see someone",4),
    w("video","vid (see) + eo","moving pictures you can see",4),
    w("supervise","super (over) + vis (see)","to watch over someone's work")]},
 {"id":"aud-hear","root":"aud","meaning":"hear","origin":"Latin","childGloss":"to hear","words":[
    w("audible","aud (hear) + ible","able to be heard"),
    w("audience","aud (hear) + ience","people who gather to hear or watch",4),
    w("audio","aud (hear) + io","sound that can be heard",4),
    w("auditorium","aud (hear) + itorium","a hall built for hearing performances"),
    w("audition","aud (hear) + ition","a tryout where someone is heard")]},
 {"id":"ped-foot","root":"ped","meaning":"foot","origin":"Latin","childGloss":"foot","words":[
    w("pedal","ped (foot) + al","a lever you press with your foot",4),
    w("pedestrian","ped (foot) + estrian","a person travelling on foot"),
    w("centipede","centi (hundred) + ped (foot)","a creature that seems to have a hundred feet"),
    w("biped","bi (two) + ped (foot)","an animal that walks on two feet"),
    w("pedestal","ped (foot) + estal","the foot or base a statue stands on")]},
 {"id":"man-hand","root":"man / manu","meaning":"hand","origin":"Latin","childGloss":"hand","words":[
    w("manual","manu (hand) + al","done by hand; or a handbook"),
    w("manage","man (hand) + age","to handle or control something"),
    w("manufacture","manu (hand) + facture (make)","to make goods (originally by hand)"),
    w("manuscript","manu (hand) + script (write)","a document written by hand"),
    w("manicure","mani (hand) + cure (care)","care given to the hands and nails")]},
 {"id":"terra-earth","root":"terr","meaning":"earth, land","origin":"Latin","childGloss":"earth or land","words":[
    w("terrain","terr (land)","a stretch of land and its features"),
    w("territory","terr (land) + itory","an area of land that belongs to someone"),
    w("terrace","terr (earth) + ace","a flat raised area of ground",4),
    w("terrier","terr (earth) + ier","a dog bred to dig into the earth"),
    w("terrestrial","terr (earth) + estrial","belonging to the earth / land")]},
 {"id":"mal-bad","root":"mal","meaning":"bad, evil","origin":"Latin","childGloss":"bad or evil","words":[
    w("malice","mal (bad) + ice","a wish to do bad to others"),
    w("malfunction","mal (bad) + function","to work badly or fail"),
    w("malevolent","mal (bad) + vol (wish)","wishing harm to others"),
    w("malnutrition","mal (bad) + nutrition","poor or bad nourishment"),
    w("malformed","mal (bad) + formed","badly or wrongly shaped")]},
 {"id":"bene-good","root":"bene","meaning":"good, well","origin":"Latin","childGloss":"good or well","words":[
    w("benefit","bene (good) + fit","something that does you good",4),
    w("beneficial","bene (good) + ficial","producing good results"),
    w("benefactor","bene (good) + factor (doer)","a person who does good by giving help"),
    w("benevolent","bene (good) + vol (wish)","kind and wishing to do good"),
    w("benign","bene (good) + ign","gentle and harmless")]},
 {"id":"mit-send","root":"mit / miss","meaning":"send","origin":"Latin","childGloss":"to send","words":[
    w("submit","sub (under) + mit (send)","to send in for someone to consider"),
    w("transmit","trans (across) + mit (send)","to send across, like a signal"),
    w("mission","miss (send) + ion","an important task someone is sent to do",4),
    w("dismiss","dis (away) + miss (send)","to send away"),
    w("permit","per (through) + mit (send)","to let through; to allow")]},
 {"id":"fract-break","root":"fract / frag","meaning":"break","origin":"Latin","childGloss":"to break","words":[
    w("fraction","fract (break) + ion","a part broken off a whole; a number part",4),
    w("fracture","fract (break) + ure","a break, especially in a bone"),
    w("fragment","frag (break) + ment","a small broken-off piece"),
    w("fragile","frag (break) + ile","easily broken")]},
 {"id":"flex-bend","root":"flex / flect","meaning":"bend","origin":"Latin","childGloss":"to bend","words":[
    w("flexible","flex (bend) + ible","able to bend without breaking"),
    w("reflect","re (back) + flect (bend)","to bend light back, as a mirror does"),
    w("reflection","re (back) + flect (bend) + ion","an image bent back by a mirror"),
    w("flex","flex (bend)","to bend a joint or muscle",4)]},
 # ---- GREEK ----
 {"id":"bio-life","root":"bio","meaning":"life","origin":"Greek","childGloss":"life","words":[
    w("biology","bio (life) + logy (study)","the study of living things"),
    w("biography","bio (life) + graph (write)","the written story of a person's life"),
    w("antibiotic","anti (against) + bio (life)","a medicine that fights living germs"),
    w("biome","bio (life) + ome","a large community of living things")]},
 {"id":"geo-earth","root":"geo","meaning":"earth","origin":"Greek","childGloss":"earth","words":[
    w("geography","geo (earth) + graph (write)","the study and description of the earth",4),
    w("geology","geo (earth) + logy (study)","the study of the earth's rocks"),
    w("geometry","geo (earth) + metry (measure)","the maths of shapes and measuring space")]},
 {"id":"graph-write","root":"graph","meaning":"write, draw","origin":"Greek","childGloss":"to write or draw","words":[
    w("autograph","auto (self) + graph (write)","a person's own signature"),
    w("paragraph","para (beside) + graph (write)","a block of written sentences",4),
    w("photograph","photo (light) + graph (draw)","a picture drawn by light",4),
    w("graph","graph (draw)","a drawing that shows information",4),
    w("biography","bio (life) + graph (write)","the written story of a life")]},
 {"id":"phon-sound","root":"phon","meaning":"sound","origin":"Greek","childGloss":"sound","words":[
    w("telephone","tele (far) + phon (sound)","a device that sends sound far away",4),
    w("microphone","micro (small) + phon (sound)","a device that picks up small sounds"),
    w("symphony","sym (together) + phon (sound)","many sounds played together"),
    w("phonics","phon (sound) + ics","learning the sounds letters make",4),
    w("megaphone","mega (big) + phon (sound)","a cone that makes the voice big and loud")]},
 {"id":"tele-far","root":"tele","meaning":"far, distant","origin":"Greek","childGloss":"far away","words":[
    w("telephone","tele (far) + phon (sound)","sends sound far away",4),
    w("television","tele (far) + vis (see)","sends pictures from far away",4),
    w("telescope","tele (far) + scope (look)","a tool to look at far-away things"),
    w("teleport","tele (far) + port (carry)","to move instantly to a far place")]},
 {"id":"photo-light","root":"photo","meaning":"light","origin":"Greek","childGloss":"light","words":[
    w("photo","photo (light)","a picture made using light",4),
    w("photograph","photo (light) + graph (draw)","a picture drawn by light",4),
    w("photosynthesis","photo (light) + synthesis","how plants make food using light"),
    w("photographer","photo (light) + graph + er","a person who takes photos")]},
 {"id":"micro-small","root":"micro","meaning":"small, tiny","origin":"Greek","childGloss":"very small","words":[
    w("microscope","micro (small) + scope (look)","a tool to look at tiny things"),
    w("microphone","micro (small) + phon (sound)","picks up small sounds"),
    w("microwave","micro (small) + wave","an oven using small waves",4),
    w("microbe","micro (small) + be (life)","a tiny living thing")]},
 {"id":"scope-look","root":"scope","meaning":"look, watch","origin":"Greek","childGloss":"to look or watch","words":[
    w("telescope","tele (far) + scope (look)","a tool to look at far things"),
    w("microscope","micro (small) + scope (look)","a tool to look at tiny things"),
    w("periscope","peri (around) + scope (look)","a tube to look over or around things"),
    w("kaleidoscope","kaleido (beautiful shapes) + scope (look)","a tube you look down to see patterns")]},
 {"id":"therm-heat","root":"therm","meaning":"heat","origin":"Greek","childGloss":"heat","words":[
    w("thermometer","therm (heat) + meter (measure)","a tool that measures heat"),
    w("thermal","therm (heat) + al","to do with heat; keeping heat in"),
    w("thermos","therm (heat)","a flask that keeps drinks hot",4),
    w("thermostat","therm (heat) + stat","a device that controls heat")]},
 {"id":"meter-measure","root":"meter / metre","meaning":"measure","origin":"Greek","childGloss":"to measure","words":[
    w("thermometer","therm (heat) + meter (measure)","measures heat"),
    w("centimetre","centi (hundred) + metre (measure)","a hundredth of a metre",4),
    w("diameter","dia (across) + meter (measure)","the measure across a circle"),
    w("speedometer","speed + meter (measure)","measures how fast you go"),
    w("perimeter","peri (around) + meter (measure)","the measure around a shape")]},
 # ---- NUMBER ROOTS ----
 {"id":"uni-one","root":"uni","meaning":"one","origin":"Latin","childGloss":"one","words":[
    w("unicycle","uni (one) + cycle (wheel)","a cycle with one wheel",4),
    w("uniform","uni (one) + form (shape)","one shape of clothing for everyone",4),
    w("unite","uni (one) + te","to join into one"),
    w("unique","uni (one) + que","one of a kind"),
    w("universe","uni (one) + verse","everything turned into one whole")]},
 {"id":"tri-three","root":"tri","meaning":"three","origin":"Greek / Latin","childGloss":"three","words":[
    w("triangle","tri (three) + angle","a shape with three angles",4),
    w("tricycle","tri (three) + cycle (wheel)","a cycle with three wheels",4),
    w("trio","tri (three) + o","a group of three"),
    w("triple","tri (three) + ple","three times as much"),
    w("tripod","tri (three) + pod (foot)","a stand with three legs")]},
 {"id":"cent-hundred","root":"cent","meaning":"hundred","origin":"Latin","childGloss":"hundred","words":[
    w("century","cent (hundred) + ury","a hundred years",4),
    w("centipede","cent (hundred) + ped (foot)","a creature with many (a 'hundred') feet"),
    w("centimetre","cent (hundred) + metre","a hundredth of a metre",4),
    w("percent","per (for each) + cent (hundred)","for each hundred"),
    w("centenary","cent (hundred) + enary","a hundredth anniversary")]},
 {"id":"multi-many","root":"multi","meaning":"many","origin":"Latin","childGloss":"many","words":[
    w("multiply","multi (many) + ply","to increase many times",4),
    w("multiple","multi (many) + ple","having many parts"),
    w("multitude","multi (many) + tude","a very large number of people or things"),
    w("multicoloured","multi (many) + coloured","having many colours",4)]},
]

# ---- PREFIXES ----
PREFIXES = [
 {"affix":"un-","meaning":"not, the opposite of","childGloss":"not","examples":["unhappy","unkind","unfair","undo"]},
 {"affix":"dis-","meaning":"not, apart, away","childGloss":"not or apart","examples":["disagree","disappear","dislike","disconnect"]},
 {"affix":"re-","meaning":"again, back","childGloss":"again or back","examples":["rewrite","return","replay","rebuild"]},
 {"affix":"pre-","meaning":"before","childGloss":"before","examples":["preview","predict","prepare","prehistoric"]},
 {"affix":"mis-","meaning":"wrongly, badly","childGloss":"wrongly","examples":["misbehave","misspell","mislead","mistake"]},
 {"affix":"sub-","meaning":"under, below","childGloss":"under","examples":["submarine","subway","subtract","submerge"]},
 {"affix":"trans-","meaning":"across, through","childGloss":"across","examples":["transport","transfer","translate","transmit"]},
 {"affix":"anti-","meaning":"against","childGloss":"against","examples":["antiseptic","antisocial","antibiotic","anticlockwise"]},
 {"affix":"super-","meaning":"above, beyond","childGloss":"above or extra","examples":["superhero","supermarket","superstar","supervise"]},
 {"affix":"inter-","meaning":"between, among","childGloss":"between","examples":["interrupt","international","internet","interact"]},
 {"affix":"semi-","meaning":"half, partly","childGloss":"half","examples":["semicircle","semifinal","semicolon","semi-detached"]},
 {"affix":"non-","meaning":"not","childGloss":"not","examples":["nonsense","nonstop","nonfiction","nonliving"]},
 {"affix":"over-","meaning":"too much, above","childGloss":"too much","examples":["overcook","overflow","overtake","overdue"]},
 {"affix":"under-","meaning":"too little, below","childGloss":"below or not enough","examples":["underground","undercook","underwater","underestimate"]},
 {"affix":"auto-","meaning":"self","childGloss":"self","examples":["automatic","autograph","autobiography","automobile"]},
 {"affix":"ex-","meaning":"out, from","childGloss":"out","examples":["exit","export","extract","exhale"]},
 {"affix":"de-","meaning":"down, remove, reverse","childGloss":"remove or down","examples":["defrost","deflate","descend","destruct"]},
 {"affix":"co-","meaning":"together, with","childGloss":"together","examples":["cooperate","coexist","coauthor","coordinate"]},
]

# ---- SUFFIXES ----
SUFFIXES = [
 {"affix":"-tion / -sion","meaning":"the act or state of","childGloss":"makes a noun (an action or thing)","wordClass":"noun","examples":["action","creation","decision","celebration"]},
 {"affix":"-ment","meaning":"the result or act of","childGloss":"makes a noun","wordClass":"noun","examples":["movement","enjoyment","argument","amazement"]},
 {"affix":"-ful","meaning":"full of","childGloss":"full of","wordClass":"adjective","examples":["joyful","careful","colourful","powerful"]},
 {"affix":"-less","meaning":"without","childGloss":"without","wordClass":"adjective","examples":["hopeless","careless","fearless","harmless"]},
 {"affix":"-ous","meaning":"full of, having","childGloss":"full of","wordClass":"adjective","examples":["dangerous","famous","nervous","poisonous"]},
 {"affix":"-able / -ible","meaning":"able to be","childGloss":"able to be","wordClass":"adjective","examples":["readable","comfortable","visible","sensible"]},
 {"affix":"-ity","meaning":"the state of being","childGloss":"makes a noun","wordClass":"noun","examples":["ability","curiosity","activity","reality"]},
 {"affix":"-ness","meaning":"the state or quality of","childGloss":"makes a noun","wordClass":"noun","examples":["kindness","darkness","happiness","sadness"]},
 {"affix":"-ly","meaning":"in a certain way","childGloss":"makes an adverb (how)","wordClass":"adverb","examples":["quickly","kindly","slowly","bravely"]},
 {"affix":"-er / -or","meaning":"a person or thing that does","childGloss":"one who does","wordClass":"noun","examples":["teacher","actor","painter","inventor"]},
 {"affix":"-ist","meaning":"a person who does or believes","childGloss":"one who does","wordClass":"noun","examples":["artist","scientist","cyclist","pianist"]},
 {"affix":"-ology","meaning":"the study of","childGloss":"the study of","wordClass":"noun","examples":["biology","geology","zoology","technology"]},
 {"affix":"-ish","meaning":"like, somewhat","childGloss":"a bit like","wordClass":"adjective","examples":["childish","reddish","foolish","greenish"]},
 {"affix":"-en","meaning":"to make or become","childGloss":"to make","wordClass":"verb","examples":["darken","strengthen","soften","brighten"]},
 {"affix":"-ward","meaning":"in the direction of","childGloss":"towards","wordClass":"adverb","examples":["forward","backward","upward","homeward"]},
 {"affix":"-hood","meaning":"the state or time of","childGloss":"the state of","wordClass":"noun","examples":["childhood","neighbourhood","brotherhood","falsehood"]},
]

data = {
 "meta":{
   "name":"Hummingbird Morphology dataset",
   "version":"1.0",
   "purpose":"Root/prefix/suffix word-attack skills for 11+ (decode unseen words)",
   "rootCount":len(ROOTS),
   "rootWordCount":sum(len(r["words"]) for r in ROOTS),
   "prefixCount":len(PREFIXES),
   "suffixCount":len(SUFFIXES),
   "notes":"Member words kept within Year 5 reach. rootFamilyId values match the vocabulary corpus where they overlap (e.g. spec-look, port-carry, dict-say, ject-throw, vol-wish via mal/bene)."
 },
 "roots":ROOTS,
 "prefixes":PREFIXES,
 "suffixes":SUFFIXES,
}
with open("hummingbird_morphology.json","w",encoding="utf-8") as fp:
    json.dump(data, fp, ensure_ascii=False, indent=2)

# validation
allwords=[ww["word"] for r in ROOTS for ww in r["words"]]
nobreak=[ww["word"] for r in ROOTS for ww in r["words"] if not ww["breakdown"] or not ww["meaning"]]
print("root families:", len(ROOTS))
print("root member words:", len(allwords))
print("avg words per root:", round(len(allwords)/len(ROOTS),1))
print("prefixes:", len(PREFIXES), "| suffixes:", len(SUFFIXES))
print("words missing breakdown/meaning:", nobreak or "none")
print("single-word roots (too thin for a cluster):", [r["id"] for r in ROOTS if len(r["words"])<3] or "none")
