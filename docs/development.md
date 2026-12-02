# Development

## Understanding the Output

### Suspicion Score

The popup doesn't show this score; it's in the JSON and feeds `scripts/analyze.js`. It indicates how "bimodal" the review distribution is:
- **0.0-0.3**: Natural distribution with plenty of middle reviews
- **0.4-0.7**: Somewhat suspicious, worth investigating
- **0.8-1.0**: Highly suspicious - very few middle reviews suggests potential fake review padding

### JSON Structure

```json
{
  "name": "Location Name",
  "address": "Full Address",
  "url": "https://www.google.com/maps/place/...",
  "scrapedAt": "2025-01-02T15:30:00.000Z",
  "stats": {
    "averageRating": 4.7,
    "totalReviews": 223,
    "distribution": {"5": 180, "4": 12, "3": 5, "2": 8, "1": 18},
    "googleKeywords": {"maintenance": 76, "team": 28}
  },
  "reviews": [
    {
      "rating": 2,
      "text": "Review text...",
      "date": "2 months ago",
      "author": "John D",
      "spellingErrors": 3,
      "flaggedKeywords": ["management", "maintenance"]
    }
  ],
  "analysis": {
    "totalScraped": 223,
    "middleReviewCount": 25,
    "suspicionScore": 0.89,
    "spellingErrorsByRating": {"5": 0.3, "4": 1.1, "3": 2.4, "2": 2.9, "1": 3.2},
    "redFlagSummary": {"mold": 3, "roach": 2, "crime": 1},
    "filteredReviews": []
  }
}
```

## Red Flag Keywords

The extension searches for mentions of:
- **Pests**: roaches, bedbugs, mice, rats, ants, etc.
- **Structural Issues**: mold, leaks, flooding, water damage
- **Safety/Crime**: theft, break-ins, drugs, police calls
- **Management**: ignored requests, unresponsive, deposit issues
- **Noise**: thin walls, loud neighbors
- **Move-out Warnings**: "worst apartment", "don't rent", "regret"

## Google Keyword Analysis

Google picks out topics from a place's reviews ("maintenance", "staff"). For each one,
the popup's "What people mention" card shows how many scraped reviews mention it, the
share of those rated ≥4★ (green, amber or red), the share rated 1★, and the red flags
those reviews name, with counts:

```
maintenance (40 reviews)
35% rated ≥4★   28% rated 1★
Red flags: noise 12 · broken 8 · slow 5
```

A topic Google highlights can turn out to be one people mostly complain about. The JSON
export also carries each topic's average rating and ≤3★ share, under
`analysis.googleKeywordCorrelation`.

## Technical Details

### Technologies Used
- **Typo.js**: Spell checking library using Hunspell dictionaries
- **WebExtensions API**: For browser integration (Manifest V3, one manifest for both browsers)
- **Content Scripts**: Run on Google Maps pages to scrape data

### Limitations
- **Ranking happens outside the extension**: Bulk Scrape saves one JSON file per location; comparing them is done afterward with `scripts/analyze.js` / `scripts/compare.html` (see [comparing](comparing.md))
- **Client-side only**: No server backend, all processing in the browser
- **Google Maps only**: Doesn't scrape Yelp, ApartmentRatings, etc.
- **No date parsing**: Dates are stored as-is ("2 months ago") not converted to timestamps
- **Page structure dependent**: May break if Google updates their HTML structure

### Privacy
This extension:
- ✅ Runs entirely locally in your browser
- ✅ Does NOT send any data to external servers
- ✅ Does NOT track you or collect analytics
- ✅ Only activates on Google Maps pages
- ✅ Keeps only the last scrape and two settings (sort order, review cap) in the browser's extension storage, so the popup reopens on it

## Development

### Making Changes

1. Run `./build.sh` (Firefox) or `./build.sh chrome`. It opens the browser on
   Google Maps with the extension loaded, in a fresh temporary profile.
2. Modify the relevant files; the extension reloads itself on save
3. Test on a Google Maps location page
4. Run `./build.sh check` before committing; each failing check says what broke
   and how to fix it

### Debugging

- Open the browser console (F12) to see `[Content]` and `[Scraper]` log messages
- Check the popup console by right-clicking the extension icon → "Inspect"
- Use `console.log` liberally in development
