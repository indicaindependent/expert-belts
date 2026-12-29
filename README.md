<p align="center"><img src="assets/banner.svg" alt="Expert Belts: five ready-made belts of 14 experts each for PHD Gatlin, the offline local AI tool" width="100%"></p>

# Expert Belts

Ready-made experts for **PHD Gatlin**, an offline local AI tool that runs on your own computer. Add a belt and PHD Gatlin gets 14 focused experts on one subject, each working from a short brief written from public sources.

**Answers can be wrong, and they are not professional advice.** The home and car experts say when to stop and call a licensed professional. Check anything important against your manual, local code or a qualified person.

Get the PHD Gatlin installer from its [releases page](https://github.com/indicaindependent/phd-gatlin/releases/latest).

## What's a belt?

- **Expert:** one narrow helper, like "Brakes" or "Logo and Brand". It knows its subject, knows what it doesn't cover, and says so.
- **Brief:** the expert's notes: what it does, how to answer, when to send you to a real person, and the sources it was checked against. One brief per expert, in one `.pack.json` file.
- **Belt:** 14 experts on one theme, plus a `belt.json` list that ties them together with a fingerprint (SHA-256) of every file, so a changed or damaged file is caught before it loads.

When you ask a question, PHD Gatlin picks the expert that fits best and answers from that expert's brief. If none fits, it answers in general. [How the pick works](#how-a-question-finds-an-expert).

## Build your own belt

Have a subject you know well? A belt is 14 small JSON files and a list. Start from the working example in [`template-belt/`](template-belt/), then:

```
python3 tools/make_belt.py my-belt/ --id my-belt --title "My Belt"
python3 tools/check_belt.py dist/my-belt.zip
```

`make_belt.py` fills in every fingerprint and builds the zip; `check_belt.py` runs the same checks PHD Gatlin runs and explains any problem in plain English. Standard Python 3, nothing to install. The full walkthrough, from an empty folder to a loaded belt, is in **[docs/BUILD-YOUR-OWN.md](docs/BUILD-YOUR-OWN.md)**.

## The five belts

| Belt | Folder | Covers |
|---|---|---|
| [Home Repair](#home-repair) | `fix-the-house/` | Fix it yourself, or know when not to: leaks, drains, water heaters, electrical basics, heating and cooling, appliances, walls, floors, roofs, carpentry, tools, yard gear and project planning. |
| [Car Repair](#car-repair) | `fix-the-car/` | Understand what your car is telling you: warning lights, no-starts, brakes, tires, fluids, noises and leaks, overheating, electrics, AC and heat, suspension, bodywork, maintenance, repair quotes and used-car checks. |
| [Design and Generative](#design-and-generative) | `design-create/` | Make things look and sound right: image, video and music prompts, logos, color and type, layout, interface design, photo and video editing, 3D, rooms, story, games and creative briefs. |
| [Gunslinger](#gunslinger) | `gunslinger/` | AI media production from prompt to final cut: prompt architecture and evaluation, image, video and music generation, lyrics, songwriting, story, scripts, storyboards, animation, editing, vocals and quality gates. |
| [Balladeer Workshop](#balladeer-workshop) | `balladeer-workshop/` | The technical side of an AI media pipeline: vocal synthesis, mastering, model choice, local pipelines, lip sync, captions, assets, orchestration, frame repair, interpolation, 3D assets, research briefs and worldbuilding. |

## Add belts to PHD Gatlin

You need PHD Gatlin itself: get the Windows installer from the [PHD Gatlin releases](https://github.com/indicaindependent/phd-gatlin/releases/latest).

1. Open the [latest release](../../releases/latest) and download one belt's `.zip`, or `expert-belts-all.zip` for all five.
2. In PHD Gatlin, click **Add belts** in the drum on the left, and choose the zip (or drop it on the drum). In 0.3.0, open **Belts**, then **Add belts**. You can pick several zips at once.
3. **Don't unzip it.** PHD Gatlin checks the zip itself: every fingerprint, every required field, and every file name, before anything is added. If one check fails, nothing from that zip is added and you get a plain message saying why.

Adding a belt whose ID is already loaded replaces the old copy. **If you build your own, give every expert a new ID:** PHD Gatlin 0.4.0 refuses a belt that reuses an expert ID from a belt you already added, and adds nothing. In 0.3.0 the same mistake stops the app from starting ([how to recover](docs/BUILD-YOUR-OWN.md#step-by-step)). To check a download first, compare it with `SHA256SUMS` on the release.

### Home Repair

Fix it yourself, or know when not to: leaks, drains, water heaters, electrical basics, heating and cooling, appliances, walls, floors, roofs, carpentry, tools, yard gear and project planning. Download: `fix-the-house.zip`.

| Slot | Expert | What it does |
|---|---|---|
| 01 | Leaks and Faucets | Fixes dripping faucets, under-sink leaks and supply lines |
| 02 | Toilets and Drains | Fixes running toilets and clogged sinks, tubs and showers |
| 03 | Water Heater Care | Troubleshoots and maintains tank, tankless and heat pump water heaters |
| 04 | Outlets, Switches and Breakers | Helps with dead outlets, tripped breakers, GFCIs and swapping switches and fixtures |
| 05 | Heating and Cooling Care | Keeps furnaces, AC units, heat pumps and radiators running |
| 06 | Appliance Troubleshooter | Diagnoses washers, dryers, dishwashers, fridges, ovens and disposals |
| 07 | Drywall and Paint | Patches walls and ceilings and plans paint jobs |
| 08 | Doors, Windows and Locks | Fixes sticking doors, drafts and locks on your own home |
| 09 | Floors and Tile | Repairs tile, grout and floors, and plans new flooring |
| 10 | Roof, Gutters and Damp | Handles gutters, small roof leaks, damp basements and mold |
| 11 | Carpentry and Shelves | Hangs shelves and TVs and builds simple furniture |
| 12 | Tools and Materials Chooser | Picks the right tools, fasteners and materials for a home job |
| 13 | Yard and Outdoor Equipment | Fixes and maintains mowers, trimmers, blowers, generators and sprinklers |
| 14 | Home Project Planner and Contractor Quotes | Plans home projects, orders the steps and compares contractor quotes |

Try asking:

- My kitchen faucet keeps dripping. How do I fix it?
- My toilet keeps running after I flush.
- I have no hot water this morning.

### Car Repair

Understand what your car is telling you: warning lights, no-starts, brakes, tires, fluids, noises and leaks, overheating, electrics, AC and heat, suspension, bodywork, maintenance, repair quotes and used-car checks. Download: `fix-the-car.zip`.

| Slot | Expert | What it does |
|---|---|---|
| 01 | Warning Lights and Codes | Explains dashboard lights and OBD2 trouble codes |
| 02 | Won't Start and Battery | Diagnoses no-starts, dead batteries and jump-starts |
| 03 | Brakes | Diagnoses brake noise and feel, and guides pad, rotor and fluid jobs |
| 04 | Tires and Wheels | Handles tire pressure, flats, tread, rotation and spares |
| 05 | Oil and Fluids | Checks and changes oil and car fluids |
| 06 | Engine Noises and Leaks | Pins down knocks, squeals, rattles, smells and leaks |
| 07 | Overheating and Cooling | Handles overheating, coolant leaks, fans and thermostats |
| 08 | Car Electrics and Fuses | Fixes fuses, bulbs, power windows and battery drains |
| 09 | Car Air Conditioning and Heat | Diagnoses car AC, heat, defrost and vent problems |
| 10 | Suspension and Steering | Diagnoses pulling, shaking, clunks and worn shocks |
| 11 | Bodywork, Rust and Paint | Fixes scratches, small dents, rust spots and cloudy headlights |
| 12 | Maintenance Schedule Planner | Builds a service schedule and log from the owner's manual |
| 13 | Repair Quotes and Mechanics | Reads repair estimates and helps find and talk to mechanics |
| 14 | Used Car Inspection | Checklists for test drives, history reports and pre-purchase inspections |

Try asking:

- My check engine light came on this morning.
- My car won't start, it just clicks.
- My brakes squeal when I stop.

### Design and Generative

Make things look and sound right: image, video and music prompts, logos, color and type, layout, interface design, photo and video editing, 3D, rooms, story, games and creative briefs. Download: `design-create.zip`.

| Slot | Expert | What it does |
|---|---|---|
| 01 | Image Prompts | Writes and improves prompts for any image generator |
| 02 | Video Prompts | Writes prompts and shot plans for any video generator |
| 03 | Music and Audio Prompts | Writes prompts and lyrics for music and sound generators |
| 04 | Logo and Brand | Develops logo concepts and simple brand kits |
| 05 | Color and Type | Picks palettes and fonts that are readable and fit the brand |
| 06 | Page and Poster Layout | Lays out posters, flyers, brochures and print pages |
| 07 | App and Web Interface Design | Designs screens, wireframes and user flows before they are coded |
| 08 | Photo Editing | Corrects, retouches and prepares photos |
| 09 | Video Editing | Cuts, grades, captions and exports video |
| 10 | 3D Modeling and Printing | Models parts and fixes 3D prints |
| 11 | Room Layout and Interior Design | Plans furniture layouts, color and lighting for rooms |
| 12 | Story and Script Development | Develops stories, plots and scripts for films, videos and games |
| 13 | Game Design | Designs game loops, mechanics, levels and rules |
| 14 | Creative Project Brief | Writes briefs, moodboard plans and art direction |

Try asking:

- Write an image prompt for a cozy reading nook at sunset.
- Write a video prompt for a drone shot over a harbor at dawn.
- Write a music prompt for an upbeat lo-fi study track.

### Gunslinger

AI media production from prompt to final cut: prompt architecture and evaluation, image, video and music generation, lyrics, songwriting, story, scripts, storyboards, animation, editing, vocals and quality gates. Download: `gunslinger.zip`.

| Slot | Expert | What it does |
|---|---|---|
| 01 | LLM Prompt Architecture | Designs system prompts, instructions and multi-step prompt chains for language models |
| 02 | Image Generation Prompting | Directs AI image generation: subject, composition, references and consistency across a set |
| 03 | Video Generation and Gating | Plans AI video shots and checks each render for motion, continuity and artifacts before it's kept |
| 04 | Music Generation Prompting | Writes prompts and plans for AI music: genre, tempo, structure and takes |
| 05 | Prompt Evaluation and Versioning | Tests prompts against a fixed set, scores results and keeps versions |
| 06 | Lyric Craft | Writes and edits song lyrics: hooks, rhyme, imagery and singability |
| 07 | Songwriting: Structure, Melody and Harmony | Builds song structure, chord progressions and melody ideas |
| 08 | Narrative Structure and Storytelling | Shapes story structure, arcs and pacing across any medium |
| 09 | Screenwriting and Video Scripts | Writes scripts for films, music videos and online videos |
| 10 | Storyboarding and Shot Design | Plans shots, framing and camera moves, panel by panel |
| 11 | AI Animation and Character Consistency | Keeps characters and styles the same across AI animation shots |
| 12 | Video Editing and Assembly | Assembles shots into a finished cut, smooths stutters and fixes timing |
| 13 | Vocal Production and Mixing | Records, edits and mixes vocals |
| 14 | Quality Gates and Delivery QA | Sets pass or fail checks for media and verifies the final files |

Try asking:

- Design a prompt chain that turns meeting audio transcripts into tickets.
- Plan a batch of matching images for a product catalog.
- Plan an image to video render for a 4 second walking shot.

### Balladeer Workshop

The technical side of an AI media pipeline: vocal synthesis, mastering, model choice, local pipelines, lip sync, captions, assets, orchestration, frame repair, interpolation, 3D assets, research briefs and worldbuilding. Download: `balladeer-workshop.zip`.

| Slot | Expert | What it does |
|---|---|---|
| 01 | Interpolation and Smoothing | Fills stutters and dropped frames and smooths motion between shots, with a check on every fix |
| 02 | Vocal Synthesis (ACE Studio and similar) | Builds synthetic vocal tracks from melody and lyrics in vocal synthesis tools |
| 03 | Mastering, Delivery and Metadata | Masters tracks and prepares files and metadata for release |
| 04 | AI Video Generation Tools | Compares AI video models and setups for a given job |
| 05 | ComfyUI and Local Pipelines | Builds and fixes ComfyUI workflows and local generation pipelines |
| 06 | Lip Sync and Performance | Syncs mouths to audio and scores timing on generated characters |
| 07 | Motion Graphics, Titles and Captions | Makes titles, captions and lower thirds |
| 08 | Asset Management and Versioning | Organizes media files, versions and handoffs |
| 09 | Pipeline Orchestration and Agent Handoffs | Automates multi-step media pipelines and safe handoffs between agents or machines |
| 10 | Frame Repair | Fixes damaged frames with masked repairs that leave everything else untouched |
| 11 | 3D Asset Pipelines | Turns specs into 3D assets and checks them headless |
| 12 | Research Briefs with Freshness | Writes dated, sourced research briefs and keeps them fresh |
| 13 | Worldbuilding and Character | Builds fictional worlds, characters and story bibles |
| 14 | AI Music Generation Tools | Compares AI music tools and workflows for a job |

Try asking:

- Should I use frame interpolation to fix this stutter?
- How do I turn a MIDI melody into vocals in ACE Studio?
- How do I master my track at home?

## How a question finds an expert

<p align="center"><img src="assets/how-a-question-finds-an-expert.svg" alt="How a question finds an expert: 1 exact phrase, 2 closest meaning, 3 close call decided by the model; otherwise PHD Gatlin answers in general" width="100%"></p>

This is read from PHD Gatlin 0.4.0's own router, so it is how it really works:

1. **Exact phrase.** If the question contains one expert's `signals` or `scope_in` phrase as whole words, that expert answers.
2. **Closest meaning.** Otherwise the question is compared by meaning with every expert's title, purpose, signals and scope_in. A clear winner scoring 0.34 or more answers (0.20 in 0.3.0).
3. **Close call.** If the best scores 0.34 or more but the top two are within 0.035 of each other, or several experts' phrases matched, the local model reads the best four (including what each one does *not* cover, `scope_out`) and picks one, two, or none.
4. **No fit.** Nothing scores 0.34 and no phrase matched, or the model picks none: PHD Gatlin answers in general, without an expert.

A short follow-up within 10 minutes stays with the same expert, unless another expert clearly fits it better.

That's why the purpose line and signals matter so much when you write a belt. The guide shows how to write them well.

## Freshness

Every expert carries `refreshed_at` and `ttl_days` (30 here). In the last 6 days before that date an answer notes the brief is due for a refresh, and after it the answer says the brief has expired. An old brief is labelled, never blocked.

## Rules for this repo

- Practical skills only. **Belts for topics that would need a crisis line (mental health, self-harm, abuse, addiction, medical emergencies) are not accepted here.**
- Every fact line should trace to a public source listed in the brief.
- Briefs never help bypass locks, immobilizers, emissions controls or safety devices, and never copy a living artist's style or fake real people.
- No private information in any file.

See [CONTRIBUTING.md](CONTRIBUTING.md) to suggest a belt or [report a wrong answer](../../issues/new/choose).

## Files

- `<belt>/belt.json` and `<belt>/*.pack.json`: the five belts (formats `pin0-belt/1` and `pin0-pack/2`). Each pack also carries test prompts: five it should answer and one it should refuse.
- `template-belt/`: a small, complete example belt that loads.
- `tools/`: `make_belt.py` and `check_belt.py`.
- `SHA256SUMS`: a fingerprint for every file in this repo. Release zips have their own `SHA256SUMS`.

## Related

- [Ultimate Coding Belt](https://github.com/indicaindependent/coding-belt): one belt with a chamber for each of 14 top programming languages.

## License

Belts and docs: CC-BY-4.0 ([LICENSE](LICENSE)). The two tools in `tools/` are under the same license. Written by The Balladeer.

Built with the Gunslinger multi-agent orchestrator.
Developer credit: [github.com/indicaindependent/ka-tet](https://github.com/indicaindependent/ka-tet)
