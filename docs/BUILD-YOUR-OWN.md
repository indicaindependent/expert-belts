# Build your own belt

This guide takes you from an empty folder to a belt loaded in PHD Gatlin. Every rule here is read from PHD Gatlin's own loader and zip checker (versions 0.3.0 and 0.4.0), and `tools/check_belt.py` applies the same rules, so if the checker passes, the app will load it.

You need Python 3 and a text editor. Nothing to install.

## The shape of a belt

```
my-belt/
  belt.json                 the list: belt ID, title, and the 14 experts with a fingerprint of each file
  first-expert.pack.json    one expert: its brief, what it covers, what it doesn't
  ...                       14 .pack.json files in all
```

- A belt holds **exactly 14** experts. 13 or 15 will not load.
- Each expert is one file named `<cartridge_id>.pack.json`, in the same folder as `belt.json`.
- `belt.json` stores the SHA-256 fingerprint of every pack file. Change one character in a pack and its fingerprint changes, so the belt won't load until you run `make_belt.py` again. That is how damaged or tampered files are caught.

## Step by step

**1. Make an empty folder and copy the example in.**

```
mkdir my-belt
cp template-belt/*.pack.json my-belt/
```

(On Windows: `copy template-belt\*.pack.json my-belt\`)

**2. Pick a subject and plan 14 experts.** One narrow job each. Write them down as a list of titles before you write any briefs. If two experts would answer the same question, merge them or split the subject differently: overlap is the main cause of the wrong expert answering.

> **Give all 14 experts new IDs before you add your belt.** Every expert ID must be unique across all the belts you add, including the example. PHD Gatlin 0.4.0 refuses a clash and adds nothing, with a message like "my-belt: expert id 'rules-explainer' is already used by the belt 'board-game-night'. Give every expert its own id. Nothing was added."
>
> PHD Gatlin 0.3.0 accepts the clash, but then it cannot load belts and **will not start** again. To recover in 0.3.0: close PHD Gatlin, delete your new belt's folder in `%LOCALAPPDATA%\PHD Gatlin\belts\`, and open it again. `make_belt.py` refuses IDs used by any belt in this repo. For belts from elsewhere, check them together first: `python3 tools/check_belt.py other-belt.zip dist/my-belt.zip`.

**3. Rename each pack file to your expert's ID** and set the same ID inside it. IDs use lowercase letters, digits and dashes, like `leak-faucet-fixer`. The file `leak-faucet-fixer.pack.json` must contain `"cartridge_id": "leak-faucet-fixer"`.

**4. Fill in each pack** (fields below). Number the slots `"01"` to `"14"`, as text in quotes.

**5. Build it.** This writes the fingerprints, writes `belt.json`, checks everything and makes the zip:

```
python3 tools/make_belt.py my-belt/ --id my-belt --title "My Belt"
```

The first time, give `--id` and `--title`. After that, `python3 tools/make_belt.py my-belt/` is enough. You get `dist/my-belt.zip` and a line starting `PASS`.

**6. Check the zip** the way the app will:

```
python3 tools/check_belt.py dist/my-belt.zip
```

**7. Add it.** In PHD Gatlin, click **Add belts** in the drum on the left (in 0.3.0: **Belts**, then **Add belts**) and choose `dist/my-belt.zip`. Don't unzip it.

**8. Try it.** Ask one question per expert, using words a real person would use. If the wrong expert answers, see [Writing purpose lines and signals](#writing-purpose-lines-and-signals).

Any time you edit a pack, run step 5 again.

## belt.json

`make_belt.py` writes this for you. For reference:

| Field | Required by the app | What it is |
|---|---|---|
| `format` | yes | Always `"pin0-belt/1"`. |
| `belt_id` | yes | The belt's ID: lowercase letters, digits and dashes, starting with a letter or digit, up to 64 characters. Adding a belt with an ID that's already loaded replaces it. |
| `title` | yes | The name people see, like `"Home Repair"`. |
| `cartridges` | yes | Exactly 14 entries, each `{"slot": "01", "cartridge_id": "...", "sha256": "..."}`. The slot and ID must match the pack file; `sha256` is the fingerprint of the pack file's exact bytes. |
| `version`, `released_at`, `license` | no | Shown for your records. `make_belt.py` fills them in. |

Keep `belt.json` plain ASCII (no curly quotes or accented letters). On Windows the app reads it using the system's code page, so other characters can break it. `make_belt.py` always writes it as ASCII.

## The pack file

One JSON file per expert. Format `pin0-pack/2`.

### Fields the app requires

| Field | What to put |
|---|---|
| `format` | `"pin0-pack/2"` |
| `cartridge_id` | The expert's ID. Must match the file name and `belt.json`. Must be unique across every belt someone might load at once. |
| `slot` | `"01"` to `"14"`, in quotes. Must match `belt.json`. |
| `title` | Short and plain: `"Brakes"`, `"Logo and Brand"`. Used when picking an expert. |
| `purpose` | One sentence: what this expert does. Used when picking an expert. See below. |
| `signals` | A list of phrases people actually type: `["brakes squeal", "soft brake pedal"]`. An exact match sends the question straight here. |
| `scope_in` | A list of what it covers. Also matched as exact phrases and used for meaning. |
| `scope_out` | A list of what it does **not** cover, ideally naming which expert does: `"gas connections (call the gas utility)"`. Used to settle close calls. |
| `brief_md` | The brief itself, in Markdown. This is the expert's only knowledge of its job: the model answers from it. |
| `care_level` | `"navigator"` (explains and helps you prepare; a professional decides), `"coach"` (teaches a skill and a plan) or `"tool"` (drafts the thing you asked for). Anything else is treated as coach. |
| `ttl_days` | Days the brief stays fresh. 30 is the house standard. |
| `refreshed_at` | When you last checked the facts, like `"2026-12-29T13:00:00Z"`. |
| `fresh_until` | A date, like `"2027-01-28"`. Set it to `refreshed_at` plus `ttl_days`. |

### Optional fields the app uses

| Field | What it does |
|---|---|
| `stale_policy` | If present, must be `"label"`: an old brief is labelled, never blocked. |
| `brief_sha256` | Fingerprint of `brief_md`. If present and wrong, the pack won't load. `make_belt.py` keeps it right. |
| `red_flags` | Phrases that mean "get a real person now", like `"smell gas"`. If one appears in a question, the answer starts with "Important: what you describe (...) needs a real person. Please contact ... as soon as you can." |
| `refer_to` | Who to contact for those, like `"911 for fire or smoke"`. Fills the "Please contact" part. |
| `fallback` | `true` makes a generalist that only answers when no other expert wins. |

### Fields the app ignores (but people read)

`risk` (`"LOW"` or `"HIGH"`; HIGH should come with `red_flags` and `refer_to`), `sources` (public links the facts were checked against), `sources_checked_at`, `tests` (sample questions with the expert that should answer; use `null` for one that no expert should take), `caution`, `stack`, `answer_kind`, `locale`, `license`, `belt`, `refresh_notes`.

### Freshness, as the app applies it

For `pin0-pack/2`, the app counts from `refreshed_at` plus `ttl_days`:

- In the last 6 days, answers add: "This expert's brief is due for a refresh by (date); it refreshes itself next time PHD Gatlin opens online."
- After it, answers add: "This expert's brief expired on (date). Connect to the internet and open PHD Gatlin to refresh it."

The expert still answers either way. To keep a belt fresh, re-check the facts, update `refreshed_at` and `fresh_until`, and rebuild.

## Writing purpose lines and signals

PHD Gatlin 0.4.0 decides which expert answers in this order (read from its router):

1. **Exact phrase.** If exactly one expert has a `signals` or `scope_in` phrase that appears in the question as whole words (any capitals), that expert answers.
2. **Closest meaning.** Otherwise it compares the question's meaning with each expert's `title`, `purpose`, `signals` and `scope_in`. A clear winner scoring at least 0.34 answers (0.20 in 0.3.0).
3. **Close call.** If the best scores at least 0.34 but the top two are within 0.035, or more than one expert had a phrase match, the model reads the best four, including each one's `scope_out`, and picks one, two or none.
4. **No fit.** If nothing scores 0.34 and no phrase matched, or the model picks none, PHD Gatlin answers in general.

A short follow-up (12 words or fewer, within 10 minutes) stays with the same expert unless it contains another expert's phrase. In 0.4.0 it also moves on when another expert clearly fits it better, so a new subject gets a new expert.

So:

- **Purpose: one sentence, concrete nouns, the job not the vibe.** Good: "Diagnoses washers, dryers, dishwashers, fridges, ovens and disposals." Weak: "Your friendly appliance helper." Naming the nearest thing it does *not* do helps too: "Nearest not-this: computers and printers."
- **Signals: what people type, not what experts say.** "dishwasher not draining", "fridge not cooling". Use 3 to 8, each two to five words.
- **No single common words.** A signal like `"water"` or `"help"` matches everything and pulls in questions for other experts.
- **No shared phrases.** If two experts in your belt both list `"leak"`, the exact-phrase step can't decide and it becomes a close call. Make phrases specific: "faucet drips", "roof leaks".
- **scope_out names the neighbour.** "computers and printers (Windows and Mac Troubleshooter)" tells the model where that question belongs.
- **Test with real questions.** Put five questions an expert should answer, and one it should refuse, in `tests`, then ask them in PHD Gatlin.

## Writing a good brief

- Start with what the expert does and doesn't do, in two lines.
- Give steps in the order a person would do them, safest first.
- Say plainly when to stop and call a professional, and who.
- Every fact line should trace to a public source in `sources`. If you can't source a number (a torque, a pressure, a dose), don't write one: tell people to check the manual.
- Keep it short. The brief is read on every answer.
- Belts on topics that would need a crisis line are not accepted in this repo.

## Zip rules

**Add belts** checks the zip before adding anything. If any check fails, nothing from that zip is added.

| Limit | Message you'll see |
|---|---|
| Zip larger than 30 MB | "The file is larger than 30 MB." |
| Not a zip (for example, a folder or a .7z) | "That file is not a zip." |
| More than 3,000 files | "The zip has too many files." |
| A path that is absolute, uses `\`, `.` or `..`, or a name that starts with something other than a letter or digit, or uses characters other than letters, digits, dot, dash, underscore and space | "The zip has an unsafe path, so nothing was added." |
| A link or special file inside | "The zip contains a link or special file, so nothing was added." |
| Unpacks to more than 80 MB | "The zip unpacks to more than 80 MB, so nothing was added." |
| No `belt.json` anywhere | "No belt.json found in the zip." |
| Two belts with the same `belt_id` in one zip | "The zip has two belts with the same id." |

One zip can hold several belts, each in its own folder with its own `belt.json`. That's how `expert-belts-all.zip` works. Hidden files such as `.DS_Store` count as unsafe names, so build zips with `make_belt.py` rather than your computer's "compress" menu.

## Common mistakes

Each line is the exact message from PHD Gatlin (the folder or file name in front will be yours). `check_belt.py` prints the same words and adds what to do.

| Mistake | Message |
|---|---|
| 13 experts (or 15) | "a belt holds exactly 14 cartridges" |
| Edited a pack and didn't rebuild | "file does not match the belt's SHA-256 (changed or corrupt)" |
| Edited `brief_md` but kept an old `brief_sha256` | "brief_sha256 does not match the brief" |
| Pack's slot or ID differs from `belt.json` | "slot or ID differs from belt.json" |
| A required field left out | "missing purpose" (or whichever fields are missing) |
| A `pin0-pack/2` field left out | "cartridge missing refreshed_at" (or `cartridge_id`, `care_level`, `ttl_days`) |
| `"stale_policy": "block"` | "cartridges never block on age (stale_policy must be label)" |
| Wrong pack format | "unknown format 'pin0-pack/3'" |
| Wrong belt format | "belt.json is not pin0-belt/1" |
| Capitals or spaces in the belt ID | "belt id 'My Belt' is not a plain name" |
| The same expert ID used in two added belts | 0.4.0: "... is already used by the belt ... Nothing was added." 0.3.0: "the same cartridge is loaded twice", and the app then will not start (see the warning above) |
| Zipped with a hidden file like `.DS_Store` | "The zip has an unsafe path, so nothing was added." |

Two mistakes the app only notices later, which `check_belt.py` catches now: `signals`, `scope_in` or `scope_out` written as one string instead of a list (it breaks expert picking), and `belt.json` with non-ASCII characters (it can fail on Windows).

## Checking several belts together

```
python3 tools/check_belt.py fix-the-house fix-the-car my-belt/
```

This also catches an expert ID used in two belts. PHD Gatlin 0.4.0 refuses it when you add the second belt; 0.3.0 doesn't catch it and will not start afterwards (see the warning above).
