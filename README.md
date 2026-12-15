# poznan-flat-prices-location
Analysis of how location affects apartment prices per m² in Poznań, based on transaction data from the Polish Real Estate Price Register

## Data quality

Before doing any analysis I went through the raw data (RCN, Poznań, layer `transakcje_lokale`, downloaded from Geoportal, last updated 2026-11-16). A few things stood out:

- Some columns are completely empty, including `lok_adres`, so there are no addresses. Location has to come from the point geometry instead.
- The market type (new build vs. resale) is filled in for only about 7% of rows, which makes it hard to separate the effect of location from the effect of a building being new.
- The layer isn't just flats. Almost a fifth of the rows are garages, plus some shops and offices. I kept only residential units (149,094 rows).
- Around 4,100 flats have no price.
- Price per m² goes from practically zero to over 2.1 million PLN, so there are clearly records that aren't normal market sales. These need to be filtered out.
- Some dates are impossible, e.g. year 100 or 9200 (probably typos like swapped digits). I limited the analysis to 2023–2026, which leaves about 35,500 flats and keeps prices comparable.

## Data cleaning

Even after limiting the data to 2023–2026, prices per m² still contained impossible values. Some prices were missing, around 3% were suspiciously low (just a few PLN per m²), and the highest one was over 2 million PLN per m². I decided to keep only flats between the 5th and 99.5th percentile, which means roughly 4,250 to 20,700 PLN per m². The lower cut is stricter because the low end had a lot of symbolic prices, while at the top only a few records were clearly wrong. After checking the remaining data, prices look realistic.

Some sales were only parts of flats, with shares such as 1/2 or 1/3. In these cases the price covers only that part, but the area is the whole flat, so the price per m² is too low. I removed 229 such sales, plus 14 unclear entries (for example "-/-" or "11"). This leaves 32,679 flats for the analysis.

## Results

I measured the distance from each flat to the Old Market Square, which I treat as the city centre. A scatter plot of all ~33,000 flats was too noisy to read, so I grouped flats by full kilometres of distance and calculated the median price per m² in each group. I used the median instead of the mean because it isn't pulled up or down by single unusual transactions.

![Median price per m² by distance from Old Market Square](figures/median_price_by_distance.png)

- Flats within about 1 km of the Old Market Square have a median price of around 12,000 PLN per m².
- At around 10 km the median drops to roughly 7,600 PLN per m², which is about 36% less.
- The decline is not even. Between 3 and 7 km prices stay at a similar level (around 10,000 PLN per m²), with a small bump at about 6 km. My guess is that this area has many new developments, which are usually more expensive, but I can't confirm it because the market type is missing for most records.
- Beyond 10 km there are very few transactions (in one group just a single flat), so the line jumps up and down and these values shouldn't be trusted much.

### Price map

![Median price per m² of flats in Poznań](figures/median_price_map.png)

To see where in the city flats are more expensive, I divided the map into hexagons and coloured each one by the median price per m² of the flats inside it. I only show hexagons with at least 10 flats, so a single unusual sale can't make an area look expensive or cheap. As on the chart above, I used the median instead of the mean.

The map confirms the main pattern: the most expensive area is around the Old Market Square, and prices generally get lower towards the edges of the city. There are exceptions, though. One of the most expensive hexagons lies about 5–6 km east of the centre, far from the Old Market Square. Since it contains at least 10 transactions, it's not a single outlier. I checked this spot, and the results are in the case study below.

### Regression models

To put a number on the effect of location, I built three linear regression models (OLS) for price per m², adding one variable at a time:

| Model | Variables | R² | Effect of 1 km from the Old Market Square |
|---|---|---|---|
| 1 | distance | 0.065 | −388 PLN per m² |
| 2 | distance + floor area | 0.077 | −359 PLN per m² |
| 3 | distance + floor area + year of sale | 0.200 | −357 PLN per m² |

In the final model, each kilometre from the Old Market Square lowers the price by about 350 PLN per m². This number barely changed when I added the year of sale, so it looks like a stable estimate. Bigger flats are slightly cheaper per m² (about 14 PLN less for each extra m²), and prices grew every year: compared with 2023, the same kind of flat cost about 1,100 PLN per m² more in 2024, 2,000 more in 2025 and 2,600 more in 2026, so the growth was slowing down.

What surprised me most is how little distance explains on its own: only about 6-7% of the differences in prices. The year of sale added more explanatory power than distance and floor area together. Location clearly matters, but for someone looking for a flat, moving further from the centre is not a reliable way to save money. Things like the age and standard of the building, which aren't in this dataset, probably matter more.


### Case study: an expensive spot in Kobylepole

On the price map, one of the most expensive hexagons was about 6 km east of the Old Market Square, in Kobylepole in the eastern part of Poznań. I filtered the flats in this area to check whether it was a real pattern or a data error.

- It contains 14 sales with a median price of about 16,700 PLN per m², similar to the most expensive parts of the centre.
- All 14 sales come from just three points, about 100–150 m apart. In this dataset, a location is the building, not the individual flat, so this is really one small group of buildings.
- Most sellers were private individuals and the market type, where filled in, was secondary, so these are resales of existing flats rather than a developer selling new ones. Prices stayed high across 2023–2026.
- One flat sold for only about 5,500 PLN per m². It turned out to be a sale of a 1/2 share, so the price covered half the flat while the area was the full flat.

This last finding matters for the whole project: the data includes sales of partial shares, which make the price per m² look too low. I removed them, and the effect of distance changed only slightly, from −354 to −357 PLN per m² per km.