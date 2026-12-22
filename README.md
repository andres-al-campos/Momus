<div align="center">

<img src="icons/icon-128.png" width="128" alt="">

# Momus

**Know what it's like to live there, before you apply.**

<a href="https://github.com/andres-al-campos/Momus/releases/latest"><img src="docs/download.svg" height="52" alt="Download the extension"></a>

Free and open source · Chrome and Firefox 142 or later · [Build from source](#option-2-build-from-source)

<p><img src="docs/demo.webp" alt="Momus scraping a place's Google Maps reviews, then its verdict on whether they look genuine"></p>

</div>

An apartment can look good in its photos and still be a year's lease you'd rather not sign. Momus is a browser extension that reads every Google Maps review for a place and analyzes their statistics to check whether they're genuine. It also pulls out what residents complain about, from leaks to management, before you spend a weekend on tours.

## Why Momus

Other extensions check Google Maps reviews for fakes. [Google Maps Review Checker](https://chromewebstore.google.com/detail/flkjbaakoopafkcdhhijmjigbcnalmpn) looks at who wrote them, flagging accounts with few reviews. [ReviewProof](https://chromewebstore.google.com/detail/naaehhkmikgmgcolkopdngphopbcnnae) gives a score and shows reviews that were removed. Momus is made for choosing an apartment:

- **It says what's wrong with the place.** Real reviews can still describe somewhere you wouldn't live, so Momus also lists the problems people name.
- **It shows its evidence.** Each part of the verdict opens to say what it measures, so you can judge it yourself.
- **It's made for comparing.** Scan a whole list of places and rank them.

## Features

### Scanning

- **Reads the reviews for you.** Momus scrolls through them, opens the long ones, and shows its progress.
- **Order and amount.** Most relevant, newest, highest or lowest first. 100, 200, 300, 500 or all reviews.
- **Remembers.** Opening Momus again shows your last scan and your options.
- **Scan a list.** Paste addresses one per line. Momus reads each in turn and saves a file per place. You can cancel partway.

### Can you trust them?

- **A verdict.** Looks genuine, Mostly genuine or Read with care, with the curve of stars and the evidence behind it.
- **Star curve.** Real reviews tend to step evenly from one star count to the next, and bought ones pile onto one rating. A smoothness score above 15 is good, and 10 to 15 is fair. A second score also lowers for a larger share of 2-star reviews: above 10 is good, and 4 to 10 is fair.
- **Five-star length.** Bought five-star reviews tend to be short, so their length is compared with the average for the place's reviews. Below half is unusual.
- **Bursts.** How much five-star reviews in the last year bunch up on the same dates. Above 1.0 is unusual.
- **Typos by rating.** Shown as evidence only, since no study shows typos alone tell real reviews from fake ones.

### What people say

- **Topics.** The ones Google picks out, such as maintenance or parking, with how many of the reviews naming each gave at least 4 stars, or 1. At least 70% is green, and below 40% is red. A topic Google highlights can turn out to be one people mostly complain about.
- **Red flags.** How many reviews gave 3 stars or fewer, and what they name: pests, leaks and mold, crime, management, noise, and trouble moving out.

### Saving and comparing

- **Copy summary.** The main points as text, with the place's address.
- **Download JSON.** Every review and number.
- **Ranked spreadsheet.** A script ranks your saved places, with weights you can change for what matters to you.
- **Side by side.** A page with one row per place and columns you can sort.

Everything runs in your browser and nothing is sent anywhere.

## Compatibility

- **Browsers:** Chrome, or Firefox 142 or later.
- **Reviews:** Google Maps only. If Google changes its page, the scan can break until Momus is updated.

## Getting Started

### Option 1: download

1. Download the zip for your browser from the [latest release](https://github.com/andres-al-campos/Momus/releases/latest).
2. Load it:
   - **Chrome:** unzip it, open `chrome://extensions`, turn on **Developer mode**, click **Load unpacked** and pick the folder.
   - **Firefox:** open `about:debugging` → **This Firefox** → **Load Temporary Add-on** and pick the zip. Firefox removes it when it quits.
3. Open an apartment on Google Maps, click Momus in the toolbar, then **Scrape reviews**.

### Option 2: build from source

Needs [Node](https://nodejs.org).

```bash
git clone https://github.com/andres-al-campos/Momus.git
cd Momus
./build.sh           # opens Firefox with Momus loaded; ./build.sh chrome for Chrome
./build.sh package   # makes the zips for both, in artifacts/
```

If a scan stops, see [troubleshooting](docs/troubleshooting.md).

## Optional Setup

- **Compare places:** see [comparing](docs/comparing.md).

## Command Line

For scans you've saved, with [Node](https://nodejs.org):

```bash
node scripts/analyze.js reviews rankings.csv   # rank the places in a folder
node scripts/reprocess.js reviews              # add newer analysis to older scans
```

`scripts/compare.html` opens in a browser and shows them side by side.

## Project Structure

```
Momus/
├── popup/           # the results, and the sums behind them
├── content/         # reads the reviews on Google Maps
├── background.js
├── lib/             # shared code and the spell checker
├── dictionaries/    # for the spell checker
├── scripts/         # ranking and comparing saved scans
├── tests/           # checks
├── dev/features/    # what each feature does
├── manifest.json
└── build.sh         # run, package, check
```

## License

[AGPL-3.0](LICENSE). Spelling is checked with [Typo.js](https://github.com/cfinke/Typo.js) and Hunspell's dictionaries. How the numbers are worked out is in [development](docs/development.md). Momus is for personal research; respect Google's terms of service.
