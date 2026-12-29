# Contributing

Thanks for helping. There are two easy ways in, and both start with an issue.

## Report a wrong answer

Use [Report a wrong answer](../../issues/new?template=report-wrong-answer.yml). Say which belt, what you asked, what was wrong and, if you can, a public source that shows what's right. Anything that could hurt someone or damage something is fixed first. Please take out names, addresses and anything private.

## Suggest a belt or an expert

Use [Suggest a belt](../../issues/new?template=suggest-a-belt.yml). Practical skills only: fixing, making, learning, planning. **Belts on topics that would need a crisis line are not accepted here** (mental health, self-harm, abuse, addiction, medical emergencies).

## Sending a belt

1. Build it with [docs/BUILD-YOUR-OWN.md](docs/BUILD-YOUR-OWN.md).
2. `python3 tools/check_belt.py your-belt/` must print `All belts passed.`
3. Every fact line in a brief should trace to a public source listed in its `sources`.
4. Open a pull request with the belt folder. Don't edit another belt's pack files in the same pull request: any change to a pack changes its fingerprint, so each change gets its own review.
5. Your belt is published under CC-BY-4.0.

## What gets turned down

- Anything that needs a crisis line, or gives medical doses, legal advice or money picks.
- Help bypassing locks, immobilizers, emissions controls or safety devices.
- Copying a living artist's style, or fake media of real people.
- Private information of any kind.
