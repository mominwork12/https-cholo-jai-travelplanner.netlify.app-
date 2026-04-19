# TravelBD Planner

TravelBD Planner is a free, lightweight Bangladesh travel planning web app.

It helps users:
- browse destinations by division, district, and category
- plan trips by budget, travelers, duration, and travel style
- compare budget vs balanced vs premium plans
- view transport, hotel, food, and tips for destinations
- save plans locally without login

## Tech Stack

- React + Vite
- Tailwind CSS
- Static JSON data (no paid API)
- localStorage for saved plans and favorites

## Why This Fits Low-Internet Users

- No backend required in version 1
- Local static data in `src/data`
- Small route-based bundles (lazy-loaded pages)
- Minimal visual overhead and mobile-first layout

## Project Structure

```text
src/
  components/
    cards/
    forms/
    layout/
    planner/
    sections/
  data/
    categories.json
    destinations.json
    districts.json
    divisions.json
    food.json
    hotels.json
    transport.json
    travel_tips.json
  lib/
    plannerEngine.js
    storage.js
    travelData.js
  pages/
    HomePage.jsx
    ExplorePage.jsx
    DestinationPage.jsx
    PlannerPage.jsx
    SavedTripsPage.jsx
    TipsPage.jsx
```

## Data Architecture

All core data is local and scalable:
- `divisions.json`
- `districts.json`
- `categories.json`
- `destinations.json`
- `transport.json`
- `hotels.json`
- `food.json`
- `travel_tips.json`

You can add destinations by adding a destination object in `destinations.json`, then optional richer entries in transport/hotels/food files.

## Main Pages

1. Home: hero, quick planner, browse by division/category, popular places
2. Explore: full filters (division, district, category, duration, budget/family/couple)
3. Destination Details: attractions, transport, hotels, food, tips
4. Planner: smart budget calculation + cheap/balanced/premium comparison
5. Saved Trips: localStorage plans
6. Tips: safety, packing, seasonal advice

## Run Locally

```bash
npm install
npm run dev
```

Open:
- `http://localhost:5173`

## Production Build

```bash
npm run build
npm run preview
```

## Free Deployment

### Netlify
- Build command: `npm run build`
- Publish directory: `dist`
- `_redirects` file included for SPA fallback

### Vercel
- Import project
- Framework preset: Vite
- Deploy

### GitHub Pages
- Uses HashRouter, so route refresh works on static hosting.

## Future Scalability (Planned)

- Firebase auth and user sync
- Reviews and community-submitted spots
- Admin data dashboard
- Bangla language support
- Map integration (OpenStreetMap)
- AI recommendation layer
