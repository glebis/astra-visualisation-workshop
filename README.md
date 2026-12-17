# Year in Review with Astra 6.3 Infographics

**Did I work on my book on three days, or did I just write about it three times?** Give your agent six fictional entries and ask it to draw the difference. You can do the whole exercise in a chat.

[See the results gallery](#results-gallery) · [Browse the six templates](#optional-browser-examples)

## Start with your agent

Open this repository in your agent’s workspace. In a file-based chat, attach the [data preparation skill](skills/year-traces/SKILL.md), the [graphics skill](skills/year-graphics/SKILL.md) and [six sample rows](templates/topics/example.csv). If your chat cannot read files, paste the two skills and the sample table. No installation or setup wizard is required.

Copy this prompt into a new chat.

> Use the year-traces and year-graphics skills. Work only with the fictional rows in `templates/topics/example.csv` or the sample I supplied. Do not search my files or accounts.
>
> For each topic and month, compare the number of entries with the number of distinct days. Make one labelled graphic with both counts on a common scale. Show how you counted Book in March, including any repeated date. Check each plotted value against the rows. Give me an SVG or standalone HTML file if you can, or draw a labelled text chart in chat. Finish with one observation and one question the records cannot answer.

<details>
<summary>Show the worked example and check your counts</summary>

[![Paired bars compare entries and distinct days. Book has three entries on two days in March and one entry on one day in April. Course has two entries on two days in April.](screenshots/entries-and-days.png)](screenshots/entries-and-days.png)

[Download the standalone HTML from GitHub’s raw file view](examples/entries-and-days.html) · [Check the six rows](templates/topics/example.csv)

**Count by hand.** Book appears on 2 March, 2 March and 9 March. Counting rows gives three entries. Counting each date once gives two days. In April, Book appears on 1 April and Course appears on 1 and 6 April.

**What stands out?** Only Book in March changes when we switch from entries to days. The sample has no March rows for Course, so we leave that combination out.

**What’s still unknown?** How much time did you spend writing on either day?

</details>

For a second pass, choose a question you care about and use five to fifteen anonymised rows from one source. Pick a period and time zone. Leave out names, message bodies, links and sensitive subjects. Share only what you are comfortable sending to your agent. You can stay with fictional data throughout. The exercise works with any agent that can follow the supplied instructions.

## Which skill should I give the agent?

| Skill | When it helps |
|---|---|
| [Year traces](skills/year-traces/SKILL.md) | Prepare a small table, define one event and check what is missing. |
| [Year graphics](skills/year-graphics/SKILL.md) | Choose a visual form, draw it and check the units. The [design guide](skills/year-graphics/references/designs.md) includes a directed routes exercise. |
| [Year experiment](skills/year-experiment/SKILL.md) | Turn one observation into a reversible change to try for a week. |
| [Data visualisation](skills/data-visualisation/SKILL.md) | Check scales, visual encoding, missing data and the claim behind a graphic. |
| [Editorial design](skills/editorial-design/SKILL.md) | Shape the result into a page, a slide sequence or a report. |
| [Art direction](skills/art-direction/SKILL.md) | Compare visual ideas and check hierarchy, margins and colour. The optional [interactive board](skills/art-direction/references/board.md) uses additional Humane setup helpers. |
| [Data motion](skills/data-motion/SKILL.md) | Introduce one mark and build up to a complete chart in a short video. |
| [Narrative scrollytelling](skills/narrative-scrollytelling/SKILL.md) | Optional. Plan a scrolling story when the reader benefits from seeing the evidence in stages. |

Keep each skill’s references, assets and scripts alongside its SKILL.md when copying folders. For a fresh chat with a different example, try the [test exercise](TEST-PROMPT.md).

## Optional browser examples

GitHub displays HTML source. Download the raw HTML file you want and open it locally in a browser. The examples work offline without a subscription. You can also use the prompts and CSVs directly with your agent.

- [Step through three messages](skills/year-graphics/assets/day.html) to see three points, two petals and one return after nine minutes.
- [Explore a fictional year](skills/year-graphics/assets/year.html) with five chart views, 14 chat prompts and downloadable skills. Try **Three messages** or **Sample year**. Use **Edit data** and **Draw chart** to change the table, then save an SVG or PNG. The [starter CSV](skills/year-graphics/assets/starter.csv) and [five SVG examples](skills/year-graphics/references/designs.md) are ready to inspect.
- Each standalone template below opens with its own sample. Weekends uses hourly counts and a separate CSV format.

| Template | Question | Files |
|---|---|---|
| [Flowers](templates/flowers/) | How many distinct topics did I work on each month? | [HTML](templates/flowers/template.html) · [CSV](templates/flowers/example.csv) · [Prompt](templates/flowers/PROMPT.md) |
| [Topics](templates/topics/) | What kept coming back from month to month? | [HTML](templates/topics/template.html) · [CSV](templates/topics/example.csv) · [Prompt](templates/topics/PROMPT.md) |
| [Score](templates/score/) | How did I move between topics? | [HTML](templates/score/template.html) · [CSV](templates/score/example.csv) · [Prompt](templates/score/PROMPT.md) |
| [Records](templates/records/) | When did meetings start and how long were they scheduled to last? | [HTML](templates/records/template.html) · [CSV](templates/records/example.csv) · [Prompt](templates/records/PROMPT.md) |
| [Two sources](templates/cross/) | What appeared only in my calendar or only in my notes? | [HTML](templates/cross/template.html) · [CSV](templates/cross/example.csv) · [Prompt](templates/cross/PROMPT.md) |
| [Weekends](templates/weekends/) | How do two types of events vary by hour on Saturdays and Sundays? | [HTML](templates/weekends/template.html) · [CSV](templates/weekends/example.csv) · [Prompt](templates/weekends/PROMPT.md) |

## Results gallery

Start with the [worked comparison](screenshots/entries-and-days.png) from the opening exercise, or explore the fictional year and six standalone templates below. Each uses its own sample data. Select any chart to see it at full size.

### A year in flowers

April has nine petals and August has two. Each petal represents a different topic recorded that month. [Explore the sample year](skills/year-graphics/assets/year.html) · [Inspect the data](skills/year-graphics/assets/example.csv)

[![Twelve monthly flowers with one petal per topic. April has the most topics at nine and August the fewest at two.](screenshots/sample-year.png)](screenshots/sample-year.png)

### Flowers

What happens when a topic repeats? April has three entries but only two petals because Book appears twice. [Try the Flowers exercise](templates/flowers/PROMPT.md)

[![April has two petals and May has one. Small rings mark the ten months without recorded topics.](screenshots/flowers.png)](screenshots/flowers.png)

### Topics

This is the distinct-days half of the [opening exercise](#start-with-your-agent). The two Book entries on 2 March share a single day. [Try the Topics exercise](templates/topics/PROMPT.md)

[![A grid shows Book on two days in March and one in April, and Course on two days in April.](screenshots/topics.png)](screenshots/topics.png)

### Score

Follow the line from Book to Course and back. The return took nine minutes. The spacing shows message order, so read the timestamps for elapsed time. [Try the Score exercise](templates/score/PROMPT.md)

[![Three connected dots trace Book at 10:00, Course at 10:04 and Book again at 10:09.](screenshots/score.png)](screenshots/score.png)

### Records

Read each disc as a 24-hour clock. The three calendar events add up to 135 scheduled minutes. [Try the Records exercise](templates/records/PROMPT.md)

[![Monthly clock faces show two April events starting at 09:00 and 16:00 and one May event starting at 10:00. Arc length shows duration.](screenshots/records.png)](screenshots/records.png)

### Two sources

Book appears in both the calendar and the notes on 3 April. A shared date and topic alone cannot tell us whether the entries describe the same event. [Try the Two sources exercise](templates/cross/PROMPT.md)

[![Three equal bars show one date and topic pair in each group. Course appears only in the calendar, Book in both sources and Exhibition only in notes.](screenshots/cross.png)](screenshots/cross.png)

### Weekends

Compare Saturdays on the left with Sundays on the right. The sample covers 81 recorded hours across eight weekends. A blank hour means the count is unknown. [Try the shorter Weekends exercise](templates/weekends/PROMPT.md) · [Use the full sample](templates/weekends/example.csv)

[![Eight rows of hourly counts for Saturdays and Sundays in April and May. Blue bars rise above the baseline and orange bars extend below it.](screenshots/weekends.png)](screenshots/weekends.png)

## Further resources

Related Humane skills include [layout-rules](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/layout-rules), [typography](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/typography), [ux-writing](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/ux-writing), [design-tokens](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/design-tokens), [brandkit](https://github.com/glebis/humane-agentic-design/tree/main/humane-craft/skills/brandkit), [jtbd](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/jtbd), [persona-review](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/persona-review), [respondent-panel](https://github.com/glebis/humane-agentic-design/tree/main/humane/skills/respondent-panel). For reports, see [tufte-report](https://github.com/glebis/claude-skills/tree/main/tufte-report). Use [wispr-analytics](https://github.com/glebis/claude-skills/tree/main/wispr-analytics) only with your own data. Keep raw exports and dictated text private. The proposed `print-production` skill is outside this kit.

## Check the kit

Run `python3 smoke.py` from the repository root for offline checks using only the Python standard library. The workshop itself requires no Python. Keep this repository limited to participant materials and fictional examples. Leave private logs, recordings, personal reports and host notes out of commits. Link to the original Humane skills when sharing the catalogue.
