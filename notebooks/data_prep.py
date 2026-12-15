import geopandas as gpd
def load_units(path):
    units = gpd.read_file(path, layer='transakcje_lokale')
    return units

load_units('../data/raw/3064_transakcje_ceny.gpkg')


def prepare_flats(all_units):
    flats = all_units[all_units['lok_funkcja'] == 'mieszkalna']
    flats['price_per_m2'] = flats['lok_cena_brutto'] / flats['lok_pow_uzyt']
    return flats