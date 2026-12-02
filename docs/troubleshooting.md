# Troubleshooting

### "Not on a Google Maps place page"
Make sure your URL contains `/maps/place/`. Navigate to the location first, don't just search for it.

### "Could not find review container"
Click on the "Reviews" tab manually first, then run the scraper.

### No reviews found
Google may have changed their page structure. Check the browser console for errors and report them as an issue.

### Scraping stops early
If the extension doesn't load all reviews, try:
1. Manually scrolling the review panel first
2. Clicking "Reviews" tab to ensure it's active
3. Disabling browser extensions that modify Google Maps
