# Comparing places

Once you've scraped several apartments, use the included `scripts/analyze.js` script to create a ranked spreadsheet:

```bash
# Create a folder for your reviews
mkdir reviews
mv ~/Downloads/gmaps_*.json reviews/

# Run the analyzer
node scripts/analyze.js reviews apartment_rankings.csv
```

This outputs a CSV file with columns:
- **Rank**: 1, 2, 3, etc.
- **Score**: Weighted ranking (higher = better)
- **Name** & **Address**: Location details
- **Critical Flags**: Count of deal-breakers (bedbugs, roaches, crime) in middle reviews
- **Important Flags**: Count of concerns (noise, maintenance, pests) in middle reviews
- **Top Middle Flags**: Most-mentioned issues in 2-4 star reviews (most trustworthy)
- **Top All Flags**: Most-mentioned issues across all reviews
- **Suspicion Score**: Likelihood of fake reviews (lower = better)
- **Middle %**: Percentage of trustworthy reviews (higher = better)

### Customizing Weights

Edit `scripts/analyze.js` to adjust what matters to you:

```javascript
// Deal-breakers (high penalty)
const CRITICAL_FLAGS = {
  'bedbugs': 100,
  'roaches': 80,
  'crime': 80,
  // Add your own...
};

// Important concerns (moderate penalty)
const IMPORTANT_FLAGS = {
  'noise': 15,
  'thin walls': 20,
  'maintenance': 10,
  // Add your own...
};
```

Higher weights = worse penalty. The script focuses on **middle review red flags** since those are most trustworthy.

### Visual Comparison Dashboard

After scraping several apartments, use the comparison dashboard for side-by-side visual analysis:

1. Open `scripts/compare.html` in your browser
2. Click "Load JSON Files" and select all files from the `reviews/` folder
3. Compare apartments side-by-side with these insights:
   - **Jaggedness Score**: Measures how U-shaped the star distribution is (lower = more natural)
   - **Keywords**: See which topics have positive vs negative sentiment
   - **Distribution Chart**: Visual representation of 1★→5★ review counts
   - **Critical Flags**: Count of deal-breakers (bedbugs, roaches, crime)

**Reading the Results:**
- **Green jaggedness** (< 3.0): Smooth curve indicating natural review distribution
- **Yellow jaggedness** (3.0-6.0): Moderate irregularity, worth investigating
- **Red jaggedness** (> 6.0): U-shaped distribution suggesting review manipulation
- **Keyword colors**: Green = mostly positive mentions (≥4★), Red = mostly negative mentions (≤3★)

**Sorting:**
Click any column header to sort by that metric. This helps you quickly find:
- Apartments with the lowest jaggedness (most authentic reviews)
- Best keyword sentiment scores
- Fewest critical flags

The dashboard uses **context-aware keyword analysis** - "no noise" is correctly identified as positive, not counted as a noise complaint.
