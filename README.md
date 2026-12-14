# Agentic inspo

A field notebook of things people make with creative tools. Each entry follows a few original works back to their makers, records how they were made, and suggests something to try.

[Browse by topic](topics/README.md) · [Browse by tool](tools/README.md) · [Agent guide](AGENTS.md)

## Find an idea

From a checkout with Python 3.9 or later, search the notes locally. No installation or API key required.

```sh
python3 scripts/search.py "firelight reflections"
python3 scripts/search.py --topic motion --tool threejs
python3 scripts/search.py --explore "ripples" --limit 3
python3 scripts/search.py --surprise --limit 2
python3 scripts/search.py --recent 7 --json
python3 scripts/search.py --read '2026/2026-12-12-astra-6.3.md#experiment-to-try-next--one-winter-hearth'
```

Search returns five ideas by default, ranked by matching words across tags, headings, takeaways and prose. Use `--recent` for calendar days including today. Explore follows the best match into neighboring topics and can go beyond the starting topic. Surprise shuffles the matching ideas. Copy a result’s final line into `--read` to get that passage and its original links. Add `--json` to any search or read.

## Selected field notes

| Collected | Field notes | Start here |
| --- | --- | --- |
| 2026-12-13 | [How many sounds does one object make?](2026/2026-12-13-sound.md) | [Kevin Ngo’s Python sound effects reel](https://x.com/kevin_t_ngo/status/2132249293318992242) |
| 2026-12-13 | [Midjourney · Building a style across a series](MIDJOURNEY.md#building-a-style-across-a-series) | [Lloyd’s film blend](https://x.com/lloydcreates/status/2132148377571701188) · [Hewar’s V9 guide](https://x.com/hewarsaber/status/2131796799195074707) |
| 2026-12-13 | [A thousand shaders, one ripple at a time](2026/2026-12-13-shaders.md) | [@gokayfem’s reel](https://x.com/gokayfem/status/2132155118778757339) · [Animated studies](https://github.com/gokayfem/glsl-studies#collections) |
| 2026-12-13 | [Following light through a flight simulator](2026/2026-12-13-flight.md) | [Felix Yang’s 14 frames](https://x.com/gofelixpy/status/2131688509824217581) |
| 2026-12-12 | [Astra 6.3, Midjourney V9 and the leap from image to scene](2026/2026-12-12-astra-6.3.md) | [Orbit a character](https://play.binal.pub/sentinel/) · [Move the sun](https://cloud-lab-lovis.vercel.app/) |

## Adding a find

Keep Midjourney prompts, style references and image series together in [Midjourney](MIDJOURNEY.md). Add new finds at the top of that page.

Use the date you found it. Add related work to the same note or start a new `YYYY/YYYY-MM-DD-topic.md` file. Give the creator credit, link the original post and any working demo, then name one detail worth borrowing. Separate what you tried from what the creator reported. Follow good ideas across disciplines.

Artwork stays with its creators. The links lead to their original posts, some of which may require an X account.

Place one hidden comment immediately below each heading worth finding. The fields are collection date, topics, tools, evidence and one actionable takeaway. Reuse existing tags where possible, use lowercase hyphenated names and put `-` for no tool. Keep headings plain. Each passage ends at the next heading of any level.

```md
## Testing wet reflections
<!-- inspo: 2026-12-13 | lighting,motion | glsl | Proposed experiment | Move one highlight across wet stone to check surface roughness. -->
```

Run `python3 scripts/search.py --build` and commit the updated topic and tool pages alongside the note. Search reads the notes directly. CI checks the generated pages with `python3 scripts/search.py --check`.
