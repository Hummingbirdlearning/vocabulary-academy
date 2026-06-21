# Hummingbird Vocabulary App — Project Context

## What we're building
A vocabulary learning app for UK independent school **11+ preparation**, designed as a
progression for students from **Year 3 through Year 6** (ages ~7–11), then **extending into
Year 7 and Year 8 as a pre-GCSE stage** — a continuous ladder from age 7 up to the start of
GCSE study. It builds the breadth and nuance needed for selective entrance exams (e.g. St Paul's
Girls', Westminster Under) and beyond. Part of Hummingbird Learning Ltd (London tutoring & EdTech).

The app is for students of **all backgrounds** — content and UI must be inclusive and
language-neutral. (If optional language support is ever added later, it must be a per-user
setting that is OFF by default and never shown to other users.)

## The core thesis (this is what makes the app different)
Most 11+ vocab apps are synonym-matching flashcard drills. This app teaches **nuance and
production** — the exact gap that decides outcomes at selective schools. Two distinct skill modes,
mirroring the two-stage entrance process:
1. **Recognition (ISEB Common Pre-Test stage):** fast, multiple-choice, breadth + morphology.
   Online adaptive test, 25-min verbal reasoning, no back button — drills should be timed.
2. **Production & nuance (bespoke written papers stage):** close-reading literary prose,
   commenting on word choice/effect, connotation, inference, and ambitious vocabulary used
   accurately in creative writing.
The whole point is moving words across the **recognition -> production bridge** (passive -> active).

## How words are chosen (corpus sourcing — this is the quality bar)
Curate the way an excellent primary/prep English teacher at a top selective school would. Words come from:
1. **Top selective schools' choices** — vocabulary the bespoke papers reward, especially the
   "why did the author choose this word?" word-choice/effect questions and the language expected
   in high-scoring creative writing.
2. **Well-known classic books** — mine the vocabulary children actually meet in the literary prose
   that unseen comprehension passages are drawn from (children's classics and canonical fiction).
3. **High-frequency, high-utility words within each semantic field** — the Tier 2 words that recur
   across many texts and contexts, not rare showy words.

## Year progression (Year 3 -> Year 8)
The corpus is a ladder, not a flat list. Words are banded by year group:
- **Year 3–4:** foundational Tier 2 words, simpler gradients (happy/sad/angry families),
  common strong verbs, basic personality adjectives, concrete sensory words.
- **Year 5:** richer gradients, connotation work begins, abstract nouns introduced, morphology,
  imagery and setting vocabulary.
- **Year 6 (11+ exam stretch):** subtle connotation, figurative metalanguage, nuanced
  action/movement, full setting/atmosphere range, production tasks.
- **Year 7–8 (pre-GCSE):** sophisticated abstract and analytical vocabulary, fuller figurative
  range, precision in tone and register — consolidating toward GCSE English.

## Semantic-field categories (the backbone of the corpus)
Each taught as a **graduated scale**, because the nuance is what comprehension tests and writing rewards:
- **Emotion** — intensity gradients (happy -> content -> delighted -> elated -> euphoric).
- **Verbs** — strong general verbs (said -> whispered/declared/retorted).
- **Action & movement** — nuanced movement (walked -> strode/sauntered/trudged/crept/darted).
- **Personality & character** — arrogant, timid, gregarious, conscientious, callous, benevolent.
- **Imagery** — figurative/descriptive language and the metalanguage to name it
  (simile, metaphor, personification, alliteration, onomatopoeia, hyperbole).
- **Senses** — sensory description across all five senses, not just visual.
- **Setting & atmosphere** — place and mood words (sombre, foreboding, serene, eerie, oppressive, tranquil).
Supporting fields (kept from earlier — aid comprehension and cohesion):
- **Connectives** (furthermore, consequently, nevertheless) and **abstract nouns**
  (resilience, integrity, prejudice, ambition).
Plus **morphology** (Latin/Greek roots + prefixes/suffixes) as a word-attack engine.

## Word data schema (the foundation — build this first)
Each word entry MUST carry rich metadata; the metadata powers every exercise type.
```json
{
  "id": "string",
  "headword": "string",
  "partOfSpeech": "string",
  "definition": "child-friendly definition",
  "tier": 2,                          // 1=everyday, 2=high-utility academic (focus here), 3=jargon
  "semanticField": "emotion",         // emotion | verb | movement | character | imagery | sensory | setting | connective | abstractNoun | multiMeaning
  "intensityRank": 4,                 // position within its gradient, e.g. annoyed=2, furious=4, livid=5
  "connotation": "negative",          // positive | neutral | negative (of the PRIMARY sense)
  "synonyms": ["string"],             // PRIMARY sense
  "antonyms": ["string"],             // PRIMARY sense
  "morphology": {
    "root": "spec",
    "prefix": null,
    "suffix": null,
    "rootFamilyId": "spec-look"       // links benevolent/malevolent etc.
  },
  "exampleSentence": "word shown in rich context",  // PRIMARY sense
  "sourceText": null,                 // optional: classic book the word/usage was drawn from
  "yearBand": 5,                      // 3 | 4 | 5 | 6 | 7 | 8 — the progression ladder
  "figurativeDevice": null,           // simile | metaphor | personification | etc. where relevant
  "senses": null                      // null = single-meaning. For "chameleon"/multiple-meaning words,
                                      // an array of >=2 sense objects, each:
                                      // { partOfSpeech, definition, synonyms, antonyms, exampleSentence, connotation }
}
```
Backward-compatibility rule: the top-level fields (definition, partOfSpeech, synonyms, antonyms,
exampleSentence, connotation) always describe the PRIMARY sense, so every existing mode keeps working
whether or not `senses` is present. Only the multiple-meaning mode reads `senses`.

Chameleon detection: a word is a multiple-meaning ("chameleon") word when `senses` is a non-null array
of length >= 2. The multiple-meaning mode queries on that — NOT on semanticField — so polysemous words
can live in any field (e.g. "coarse" stays in sensory but carries two senses). The `multiMeaning`
semanticField value is only for pure trap words (flag, host, spring) whose main identity IS being polysemous.

Design rule: if the schema is rich, ~10 exercise types fall out of one dataset cheaply.
If it's just word->definition, the app is stuck as flashcards forever.

## Learning modes
**Recognition modes (ISEB):** synonym/antonym, odd-one-out, cloze, multiple-meaning (polysemy),
analogies (word relationships), timed adaptive drilling.
**Production/nuance modes (bespoke):** gradient ordering (drag words onto an intensity scale),
connotation sorting (same denotation, sort by feeling — thin/slender/scrawny/gaunt),
word-in-context inference, morphology builder (decode unseen word from root+affix),
sentence generation (child writes a sentence using the target word).
Filter every mode by yearBand so each child gets level-appropriate words. Layer **spaced repetition**.

## Drill UX rules (NON-NEGOTIABLE — these protect the child from fatigue)
A drill that never visibly ends is stressful for a child. Every mode MUST follow these:
1. **Category-scoped:** before a drill, the child picks ONE category (Emotion, Verbs,
   Action & Movement, Personality, Imagery, Senses, Setting, Connectives, Abstract Nouns,
   Multiple-Meaning) or "Mixed". The drill only uses words from that semanticField, within the
   active year band. Never drill the whole corpus at once.
2. **Finite rounds:** each round is a FIXED length, default 12, adjustable up to a maximum of 30,
   drawn without replacement. If the category has fewer words than the round length, use all of them.
3. **Always show progress:** "Question 4 of 12" plus a progress bar, visible at all times, so the
   child always knows how much is left.
4. **Completion screen:** every round ends with the score and buttons to repeat, choose another
   category, or finish. Prioritise unseen or previously-wrong words when selecting the round's words.
This applies to every current and future mode.

## AI layer (the edge)
- **Auto-marking sentence generation:** child writes a sentence, the model judges accurate usage
  and gives feedback. Trains the production skill examiners reward. No static app does this.
- **On-demand fresh context passages:** generate new short passages embedding target words.
- API calls MUST go through a server-side proxy (Netlify Functions / serverless), never
  client-side — protect the API key. (Same pattern as ReadWell.)

## Tech path (follow the proven Hummingbird pattern)
1. **Standalone HTML prototype FIRST** — single self-contained file, validate schema + modes fast,
   easy to trial with a student (Ruth, prepping SPGS + Westminster Under at 11+).
2. **Then migrate to Next.js + Supabase + Vercel** for production once content & modes are proven.
   Reuse role-based access (admin/teacher/student), Hummingbird branding, GitHub/Vercel CI/CD.

## Environment notes
- Windows machine, VS Code, PowerShell. Prefer one terminal command at a time.
- Hummingbird branding throughout; factual, neutral, inclusive language in all student-facing content.

## Build order
1. Word schema + a small seed corpus (~40 words across the categories and year bands) to prove the model.
2. Standalone HTML prototype with 2–3 modes working (start with synonym drill + gradient ordering).
3. Expand corpus and modes.
4. Migrate to Next.js/Supabase/Vercel.
