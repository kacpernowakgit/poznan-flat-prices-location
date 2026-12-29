import geopandas as gpd

def load_units(path):
    units = gpd.read_file(path, layer='transakcje_lokale')
    return units

def prepare_flats(all_units):
    flats = all_units[all_units['lok_funkcja'] == 'mieszkalna']
    flats['price_per_m2'] = flats['lok_cena_brutto'] / flats['lok_pow_uzyt']
    return flats

def clean_data(flats):
    flats = flats[(flats['dok_data'].dt.year >= 2023) & (flats['dok_data'].dt.year <= 2026)]
    return flats