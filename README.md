# Expert Belts

Five ready-made expert belts for local AI assistants that load the pin0-pack/2 format. Each belt holds exactly 14 experts.

| Belt | Folder | Covers |
|---|---|---|
| Home Repair | `fix-the-house/` | leaks, drains, water heaters, electrical basics, heating and cooling, appliances, walls, floors, roofs, carpentry, tools, yard gear, project planning |
| Car Repair | `fix-the-car/` | warning lights, no-starts, brakes, tires, fluids, noises and leaks, overheating, electrics, AC and heat, suspension, bodywork, maintenance, repair quotes, used car checks |
| Design and Generative | `design-create/` | image, video and music prompts, logos, color and type, layout, interface design, photo and video editing, 3D, rooms, story, games, creative briefs |
| Gunslinger | `gunslinger/` | AI media production: prompt architecture and evaluation, image, video and music generation, lyrics, songwriting, story, scripts, storyboards, animation, editing, vocals, quality gates |
| Balladeer Workshop | `balladeer-workshop/` | vocal synthesis, mastering, video and music model choice, local pipelines, lip sync, captions, assets, pipeline orchestration, frame repair, interpolation, 3D assets, research briefs, worldbuilding |

## Format

- Each expert is `<cartridge_id>.pack.json` (format `pin0-pack/2`) with a markdown brief, signals for routing, scope lines, sources, and tests: five in-scope prompts and one off-topic prompt the host must refuse.
- Each folder's `belt.json` (format `pin0-belt/1`) lists the 14 experts with the sha256 of each file. `SHA256SUMS` covers every file in this repo.
- `ttl_days` is 30 from `refreshed_at`, and `fresh_until` gives the same date. After that, experts show as stale until refreshed.

## Safety

- House and car experts state when to stop and call a licensed professional (gas, the main electrical panel, structural work, asbestos or lead, refrigerant, airbags, high-voltage hybrid and EV parts, fuel leaks). Experts with immediate dangers carry `red_flags` and `refer_to`.
- No expert gives health, legal, money or crisis advice. No bypassing locks, immobilizers, emissions controls or safety devices. No copying a living artist's style and no fake media of real people.
- Codes and specs vary. Experts say to check the owner's manual or local code and never invent torque, pressure or wiring figures.

## License

CC-BY-4.0. Written by The Balladeer.

Built with the Gunslinger multi-agent orchestrator.
Developer credit: [github.com/indicaindependent/ka-tet](https://github.com/indicaindependent/ka-tet)
