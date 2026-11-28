# The World in One Image — Saturday 28 November 2026

[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ELGANTENG/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ELGANTENG/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for [news-image-20261128](https://make.fun/bounty/news-image-20261128):
sum up Saturday 28 November 2026's world news in one image.

## The image

A newspaper front page, **"The World Today"**, drawn entirely in code —
every letter, panel, pictogram and the world map is rendered
programmatically with Pillow, with no photos and no external assets. The
masthead names the day, **Saturday 28 November 2026**, and every story on
the page carries a "28 NOV 2026" label. The page holds fourteen stories
first reported that day:

- **Hero — Kunar, Afghanistan:** a blast at a mining-explosives depot
  beside a school in Asadabad kills 10 and injures 110, most of them
  children; officials blame negligence at the depot.
- **Hero — Taiwan:** voters back scrapping the "nuclear-free homeland"
  policy, 7,434,677 yes (62%) to 4,557,768 no; the KMT holds Taipei, the
  DPP takes Taichung, and China sends 33 warplanes and 8 warships around
  the island.
- **Hero — Ukraine:** Russia claims 1,246 Ukrainian drones downed
  overnight, 400+ headed at Moscow (claim unverified); Ukraine says
  Russia launched 162, 141 downed; Kyiv proposes a Black Sea ceasefire.
- **Riyadh:** Saudi defences intercept a Houthi cruise missile aimed at
  Riyadh — the third weapon type fired at the kingdom in 72 hours.
- **Gaza:** an Israeli strike kills two MSF staff outside a Gaza City
  clinic; MSF staff killed in Gaza now 17.
- **Victoria, Australia:** the Liberals win in a landslide, ending 12
  years of Labor; Jess Wilson is set to become the first popularly
  elected female premier.
- **Berlin:** the Bundestag passes a record €556bn budget for 2027,
  317–260, with €210.4bn new borrowing and €12bn for Ukraine.
- **Kenya:** doomsday cult leader Paul Mackenzie is convicted of the
  manslaughter of 123 more followers (Shakahola).
- **Peru:** an Air Force helicopter crashes on a rescue mission in the
  VRAEM valley, 8 killed, 1 survivor; El Niño floods hit Peru and
  Ecuador.
- **Myanmar:** an airstrike on a wedding venue kills about 20, witnesses
  say.
- **Uganda:** Africa's first trial of an mRNA vaccine against the
  Bundibugyo Ebola strain begins.
- **Canada:** the top court largely upholds Quebec's religious-symbols
  ban.
- **Kuwait:** an Iranian-made drone kills two Italians in Kuwait, Italy
  says.
- **Markets:** S&P 500 +1.6% to 7,297; Nasdaq +2.31%; Nikkei +2.11%;
  Brent ~$90.84; gold $3,668.50, +3.75%. Also: Spain votes Sunday in a
  snap election, with conservatives leading the polls.

A small world map marks every story location, a timeline strip runs from
the morning blast in Kunar to the evening Taiwan results, and a date-check
line at the foot states that every story above was first reported on
28 November 2026. Every story is sourced in [SOURCES.md](SOURCES.md).

## How it runs

`generate_image.py` (Python 3 + Pillow, using the DejaVu fonts on the
machine) draws `entry.png`: masthead, three hero panels with hand-drawn
pictograms, ten story panels, a schematic world map, a markets strip and
a timeline. No network, no randomness, no timestamps — running it twice
gives byte-identical output.

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), byte for byte.

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Output: one PNG, 1024×1024, well under the 1 MiB limit.

## License

MIT — see [LICENSE](LICENSE).
