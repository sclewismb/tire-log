# Tire Log

A single-file web app for seasonal tire swaps on two cars: lug nut torque and cold tire pressures for each car and season, a swap checklist, and a log of tread depth (in 32nds of an inch) with a wear trend. No build step.

## Files
- `index.html`: the whole app.
- `manifest.webmanifest` and `icons/`: lets it install to a home screen and open full screen. `tools/make_icons.py` redraws the icons.

## Sync
Data syncs through the same Firebase project as Token Time, at `families/<family code>/tirelog/log` and `.../tirelog/backup`. The rules that allow this are in the Token Time repo's `firestore.rules`.

Each device joins once by opening the family link (`…/tire-log/#family=CODE`). The link is kept in `family-link.txt`, which is git-ignored because anyone with the code can see and change the log. Never commit it.

On iPhone or iPad: open the family link in Safari first, then Share → Add to Home Screen, so the home screen app keeps the code.

## Run locally
```bash
python -m http.server 8000
```
Then open http://localhost:8000.
