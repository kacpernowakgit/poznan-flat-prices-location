# poznan-flat-prices-location
Analysis of how location affects apartment prices per m2 in Poznań, based on transaction data from the Polish Real Estate Price Register

## Data quality

Before doing any analysis I went through the raw data (RCN, Poznań, layer `transakcje_lokale`, downloaded from Geoportal, last updated 2026-11-16). A few things stood out:

- Some columns are completely empty, including `lok_adres`, so there are no addresses. Location has to come from the point geometry instead.
- The market type (new build vs. resale) is filled in for only about 7% of rows, which makes it hard to separate the effect of location from the effect of a building being new.
- The layer isn't just flats. Almost a fifth of the rows are garages, plus some shops and offices. I kept only residential units (149,094 rows).
- Around 4,100 flats have no price.
- Price per m² goes from practically zero to over 2.1 million PLN, so there are clearly records that aren't normal market sales. These need to be filtered out.
- Some dates are impossible, e.g. year 100 or 9200 (probably typos like swapped digits). I limited the analysis to 2023–2026, which leaves about 35,500 flats and keeps prices comparable.

## Data cleaning

Even after limiting the data to 2023–2026, prices per m² still contained impossible values. Some prices were missing, around 3% were suspiciously low (just a few PLN per m²), and the highest one was over 2 million PLN per m². I decided to keep only flats between the 5th and 99.5th percentile, which means roughly 4,250 to 20,700 PLN per m². The lower cut is stricter because the low end had a lot of symbolic prices, while at the top only a few records were clearly wrong. After checking the remaining data, prices look realistic. This leaves almost 33,000 flats for the analysis.
