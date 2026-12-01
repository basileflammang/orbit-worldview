# Orbit Worldview

A single-file, offline "relationship console" that combines an Orbit network (people, circles, closeness, check-in rhythms) with message history. It has these views:

- **Worldview:** globe, orbit and rings, a check-in queue, a person sheet, a timeline strip and a time-machine slider.
- **Insights:** open loops, people pulling away or leaning in, and who carries each conversation.
- **You:** portrait, playbook, mirror and yearly numbers.
- **Analysis:** graph, timeline, attention stream, origins, groups and analytics.
- **Data tools:** a reconcile page and an export back to Orbit's backup format.

**This copy contains no real data.** Every person, handle, message and story in `worldview-demo.html` is invented by `make_demo_data.py`.

## Files

| File | What it is |
|---|---|
| `worldview-demo.html` | The app with fictional demo data. Open it in a browser; it works offline. |
| `worldview-template.html` | The app with no data at all. It holds one `__DATA__` placeholder. |
| `make_demo_data.py` | Generates `demo_data.json`, a fictional dataset in the format the app expects. |
| `build.py` | Puts a data file into the template: `python3 build.py demo_data.json worldview.html` |
| `THIRD_PARTY.md` | Licences for the libraries bundled in the template. |

## Run it

```bash
python3 make_demo_data.py
python3 build.py demo_data.json worldview.html
open worldview.html
```

Python 3.9+, standard library only. The demo dataset is random but seeded, so it is the same each time. Dates are relative to the day you run it.

## Using your own data

`build.py` accepts any JSON file with the same shape as `demo_data.json`. The easiest way to learn the format is to read `make_demo_data.py` from top to bottom; every field the app reads is generated there.

| Key | What it holds |
|---|---|
| `config` | Home city, the cities you lived in (`moves`), which city each circle belongs to (`circleLoc`), the export date. |
| `entities` | One record per person. `orbit` holds what you track by hand; `ig` holds what comes from messages. A person can have either or both. |
| `mx` | Per-chat metrics keyed by chat id: half-year closeness, who starts, reply times, hours, tone rates, last message, silences. |
| `self` | Yearly numbers about you, a day-by-day message calendar, a weekday × hour heatmap, and chat survival curves. |
| `briefs`, `portrait`, `mirror`, `groups` | Optional written analysis. The app hides those sections when a key is missing. |
| `orbitRaw` | An Orbit backup (version 4). The Export page writes your changes back into this format. |
| `edges`, `origin`, `bridge` | Who is connected to whom, how people entered your life, and who links your circles. |

Cities the globe knows are listed in `CITIES` in the template; add more under `config.cities` as `{"Name": [lat, lon, "IANA/Zone", "CC"]}`.

## Privacy

The app makes no network requests except for Google Fonts. Everything you change (rhythms, logged contacts, links, notes) is stored in your browser's local storage.

A build made from real messages contains personal details about other people, so keep it to yourself.
