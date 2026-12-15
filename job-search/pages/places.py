"""Clean place names for the page filters, so one city is one choice.

A job ad's location and a catalogue's City cell stay as posted in their files; this module reads
them when the page is built. To merge another spelling of a city, add it to CITIES. To correct one
odd value no rule covers, add it to FIXES.
"""

import re
import sys
import unicodedata

# ======================================================================================
#                                      NAME TABLES
# ======================================================================================
# Name shown on the page -> other spellings. English where a common English name exists.

# Countries and regions: shown only when the ad names no city.
COUNTRIES: dict[str, tuple[str, ...]] = {
    "Spain": ("España", "ES", "ESP"),
    "Germany": ("Deutschland", "DE", "DEU"),
    "Netherlands": ("Nederland", "The Netherlands", "NL", "NLD"),
    "Belgium": ("België", "Belgique", "BE", "BEL"),
    "Austria": ("Österreich", "AT", "AUT"),
    "Denmark": ("Danmark", "Danemark", "DK", "DNK"),
    "Ireland": ("Republic of Ireland", "IE", "IRL"),
    "Finland": ("Suomi", "FI", "FIN"),
    "Sweden": ("Sverige", "SE", "SWE"),
    "Norway": ("Norge", "NO", "NOR"),
    "United Kingdom": ("UK", "U.K.", "U.K", "GB", "GBR", "Great Britain"),
    "United States": ("US", "U.S.", "U.S", "USA", "United States of America"),
    "France": ("FR",),
    "Switzerland": ("Schweiz", "CH"),
    "Canada": (),
    "Poland": (),
    "Romania": (),
    "Japan": (),
    "Korea": ("South Korea",),
    "China": (),
    "Portugal": (),
    "Italy": ("Italia",),
}  # fmt: skip

REGIONS: dict[str, tuple[str, ...]] = {
    "England": (),
    "Scotland": (),
    "Wales": (),
    "Northern Ireland": (),
    "Catalonia": ("Cataluña", "Catalunya"),
    "Basque Country": ("País Vasco", "Euskadi"),
    "Andalusia": ("Andalucía",),
    "Valencian Community": ("Comunidad Valenciana", "Comunitat Valenciana"),
    "Galicia": (),
    "Castilla y León": ("Castile and León", "Castilla and León"),
    "Asturias": ("Principality of Asturias",),
    "Bavaria": ("Bayern",),
    "North Holland": ("Noord-Holland",),
    "South Holland": ("Zuid-Holland",),
    "North Brabant": ("Noord-Brabant",),
    "South Limburg": (),
    "Randstad": ("The Randstad",),
    "Skåne County": ("Skåne län", "Skåne"),
    "Västra Götaland County": ("Västra Götalands län",),
    "Östergötland County": ("Östergötlands län",),
    "Central Jutland": ("Central Jutland region", "Central Denmark Region"),
    "North Denmark": ("North Denmark Region",),
    "Derbyshire": (),
    "Gloucestershire": (),
    "Bedfordshire": (),
    "County Donegal": (),
}  # fmt: skip

AREAS = COUNTRIES | REGIONS

CITIES: dict[str, tuple[str, ...]] = {
    # Spain
    "Valencia": ("València",),
    "Madrid": (),
    "Barcelona": (),
    "Seville": ("Sevilla",),
    "Bilbao": ("Bilbo",),
    "Málaga": (),
    "Zaragoza": ("Saragossa",),
    "Alicante": ("Alacant",),
    "Castellón": ("Castellón de la Plana", "Castelló", "Castelló de la Plana"),
    "Elche": ("Elx",),
    "A Coruña": ("La Coruña", "Coruña"),
    "San Sebastián": ("Donostia", "Donostia-San Sebastián"),
    "Girona": ("Gerona",),
    "Granada": (),
    "Murcia": (),
    "Vigo": (),
    "Pamplona": ("Iruña",),
    "Gijón": (),
    "Santander": (),
    "Valladolid": (),
    "Córdoba": (),
    "Palma": ("Palma de Mallorca",),
    "Las Palmas de Gran Canaria": ("Las Palmas",),
    "Santiago de Compostela": (),
    "Paterna": (),
    "Reus": (),
    "Gandia": (),
    "Almería": (),
    "León": (),
    "Burgos": (),
    "Marbella": (),
    "Vitoria-Gasteiz": ("Vitoria",),
    # Belgium
    "Brussels": ("Brussel", "Bruxelles"),
    "Antwerp": ("Antwerpen", "Anvers"),
    "Ghent": ("Gent", "Gand"),
    "Leuven": ("Louvain",),
    "Liège": ("Luik",),
    "Bruges": ("Brugge",),
    "Mechelen": ("Malines",),
    "Hasselt": (),
    "Charleroi": (),
    "Kortrijk": ("Courtrai",),
    "Ostend": ("Oostende",),
    "Sint-Truiden": ("St-Truiden", "St. Truiden"),
    # Austria
    "Vienna": ("Wien", "Innere Stadt"),
    "Graz": (),
    "Linz": (),
    "Salzburg": (),
    "Innsbruck": (),
    "Klagenfurt": ("Klagenfurt am Wörthersee",),
    "Villach": (),
    "Hagenberg": ("Hagenberg im Mühlkreis",),
    "Sankt Pölten": ("St. Pölten", "St Pölten"),
    "Leoben": (),
    # Netherlands
    "Amsterdam": (),
    "Rotterdam": (),
    "The Hague": ("Den Haag", "'s-Gravenhage", "s-Gravenhage"),
    "Utrecht": (),
    "Eindhoven": (),
    "Delft": (),
    "Groningen": (),
    "Leiden": (),
    "Nijmegen": (),
    "Enschede": (),
    "'s-Hertogenbosch": ("Den Bosch", "s-Hertogenbosch"),
    "Arnhem": (),
    "Breda": (),
    "Maastricht": (),
    "Haarlem": (),
    "Almere": (),
    "Amersfoort": (),
    "Apeldoorn": (),
    "Wageningen": (),
    # Denmark
    "Copenhagen": ("København", "Kobenhavn", "Koebenhavn", "Kbh.", "Kbh"),
    "Aarhus": ("Århus",),
    "Odense": (),
    "Aalborg": ("Ålborg",),
    "Kongens Lyngby": ("Lyngby", "Kgs. Lyngby"),
    "Ballerup": (),
    # Ireland
    "Dublin": ("County Dublin",),
    "Cork": ("County Cork",),
    "Galway": ("County Galway",),
    "Limerick": ("County Limerick",),
    "Maynooth": (),
    # Finland
    "Helsinki": ("Helsingfors",),
    "Espoo": ("Esbo",),
    "Tampere": ("Tammerfors",),
    "Oulu": ("Uleåborg",),
    "Turku": ("Åbo",),
    "Vantaa": (),
    "Jyväskylä": (),
    "Lappeenranta": (),
    # Sweden
    "Stockholm": ("Stockholms län",),
    "Gothenburg": ("Göteborg",),
    "Malmö": (),
    "Uppsala": (),
    "Linköping": (),
    "Lund": (),
    "Jönköping": (),
    "Luleå": (),
    "Umeå": (),
    # Norway
    "Oslo": (),
    "Bergen": (),
    "Trondheim": (),
    "Stavanger": (),
    "Tromsø": (),
    "Kristiansand": (),
    # United Kingdom
    "London": ("South Kensington",),
    "Cambridge": (),
    "Oxford": (),
    "Manchester": (),
    "Edinburgh": (),
    "Bristol": (),
    "Glasgow": (),
    "Birmingham": (),
    "Leeds": (),
    "Belfast": (),
    "Cardiff": (),
    "Newcastle upon Tyne": ("Newcastle",),
    "Sheffield": (),
    "Nottingham": (),
    "Liverpool": (),
    "Southampton": (),
    "Coventry": (),
    "Leicester": (),
    "Loughborough": (),
    "Cranfield": (),
    "Derby": (),
    # Germany
    "Berlin": (),
    "Munich": ("München", "Muenchen"),
    "Hamburg": (),
    "Cologne": ("Köln", "Koeln"),
    "Frankfurt": ("Frankfurt am Main",),
    "Stuttgart": (),
    "Düsseldorf": ("Duesseldorf",),
    "Dresden": (),
    "Leipzig": (),
    "Hannover": ("Hanover",),
    "Nuremberg": ("Nürnberg",),
    "Bremen": (),
    "Bonn": (),
    "Karlsruhe": (),
    "Heidelberg": (),
    "Darmstadt": (),
    "Aachen": (),
    "Freiburg": ("Freiburg im Breisgau",),
    "Münster": (),
    "Essen": (),
    "Dortmund": (),
    "Kiel": (),
    "Tübingen": ("Tuebingen",),
    "Erlangen": (),
    "Potsdam": (),
    "Mannheim": (),
    "Augsburg": (),
    "Braunschweig": ("Brunswick",),
    "Konstanz": ("Constance",),
    "Kassel": (),
    "Wuppertal": (),
    "Garching": ("Garching near Munich", "Garching bei München"),
    "Oberpfaffenhofen": ("Weßling", "Wessling", "Oberpfaffenhofen-Weßling"),
    # Luxembourg (the country shares the name, so it is listed once, as the city)
    "Luxembourg": ("Luxemburg", "Luxembourg City", "LU"),
    "Esch-sur-Alzette": ("Belval",),
    # Elsewhere
    "Paris": (),
    "Zurich": ("Zürich",),
    "Milan": ("Milano",),
    "New York": ("New York City", "NYC"),
    "San Francisco": (),
    "Montreal": ("Montréal",),
    "Toronto": (),
    "Washington": ("Washington DC", "Washington D.C."),
    "Limassol": (),
    "Vilnius": (),
}  # fmt: skip

# A whole location or one piece of it, as posted -> its places, for values no rule can read.
# A comma list of cities in a job ad belongs here: the rules read a comma as "city, region".
FIXES: dict[str, list[str]] = {
    "all German offices": ["Germany"],
    "several German offices": ["Germany"],
    "Offices across Spain": ["Spain"],
    "Rijnstraat 8 te Den Haag": ["The Hague"],
    "AI lab in Milan": ["Milan"],
    "Odyssey in Elche": ["Elche"],
    "Pleasanton US": ["Pleasanton"],
    "Greenville innovation": ["Greenville"],
    "Lilt, Inc.": [],
    "SCRM - Lidl International Hub": [],
    "Paper affiliations": [],
    "Leuven, Gent": ["Leuven", "Ghent"],
    "Cardiff, London or Remote (UK)": ["Cardiff", "London"],
    "Salzburg, Wien (full remote)": ["Salzburg", "Vienna"],
    "Valencia, Nürnberg, Abu Dhabi, home office": ["Valencia", "Nuremberg", "Abu Dhabi"],
    "Klagenfurt, Graz, Innsbruck, Vienna, Linz, Hagenberg": ["Klagenfurt", "Graz", "Innsbruck", "Vienna", "Linz", "Hagenberg"],
    "A Coruña, Bilbao, Granada, Madrid, Reus, Sevilla & Valencia, es": ["A Coruña", "Bilbao", "Granada", "Madrid", "Reus", "Seville", "Valencia"],
}  # fmt: skip

# ======================================================================================
#                                        READING
# ======================================================================================
BRACKETS = re.compile(r"\([^)]*\)|\[[^\]]*\]")
WORK_MODE = re.compile(
    r"(?:\b(?:fully|full)[ -]|\b100 ?% ?)?\b(?:hybrid|remote(?: job| in)?|remoto|teletrabajo|on-?site|home ?office)\b",
    re.IGNORECASE,
)
# Between places an ad offers as alternatives. A comma is not one: in an ad it reads "city, region".
# Lower case only for the one-letter words: "O Porriño" is a town.
ALTERNATIVES = re.compile(
    r"[;/|+&]|\s[-–—]\s|\b(?:and/or|and|or|oder|und|eller|och|og|ou|et)\b|(?-i:\s[oy]\s)", re.IGNORECASE
)
# "80331 München", "D-80331", "1098 XG Amsterdam", "114 28 Stockholm"
POSTCODE = re.compile(r"^(?:[A-Z]{1,2}-)?(?:\d{4}\s?[A-Z]{2}|\d{3}\s\d{2}|\d{4,5})\s+|\s+\d{4,5}$")
AROUND = re.compile(
    r"^(?:greater|city of|anywhere in|all of)\s+"
    r"|\s+(?:metropolitan (?:area|region)|metro area|area|municipality|campus|head|headquarters|hq|offices?)$",
    re.IGNORECASE,
)
NOT_A_PLACE = re.compile(
    r"^(?:(?:city )?not\b|unknown\b|n/?a$|tbd$|various\b|multiple\b|several\b|others?\b|\d+ more\b"
    r"|emea$|europe$|eu$|worldwide$|global$|anywhere\b)",
    re.IGNORECASE,
)
# After a city name these start a longer name of another town ("Bergen op Zoom"), not a district.
LINK_WORDS = ("am", "an", "bei", "im", "in", "op", "aan", "de", "del", "la", "le", "upon", "under", "sur", "near", "en")


def fold(text: str) -> str:
    """Lower case without accents, to compare two spellings of one name."""
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c)).casefold()


def spellings() -> dict[str, str]:
    """Every listed spelling (folded) -> the name shown, failing on a spelling listed twice."""
    found: dict[str, str] = {}
    for table in (AREAS, CITIES):
        for name, others in table.items():
            for spelling in (name, *others):
                owner = found.setdefault(fold(spelling), name)
                assert owner == name, f"{spelling!r} is listed under both {owner!r} and {name!r}"
    return found


SPELLINGS = spellings()
FIXED = {fold(posted): places for posted, places in FIXES.items()}

# A listed name of four letters or more, followed by a district, a suffix or the country:
# "Berlin-Kreuzberg", "København Ø", "London United Kingdom". Shorter ones would catch country codes.
STARTS_WITH_LISTED = re.compile(
    "(" + "|".join(re.escape(s) for s in sorted(SPELLINGS, key=len, reverse=True) if len(s) >= 4) + ")"
    r"[ -](?!(?:" + "|".join(LINK_WORDS) + r")\b)"
)


def title_case(name: str) -> str:
    words = name.title().split(" ")
    return " ".join(word.lower() if i and word.lower() in LINK_WORDS else word for i, word in enumerate(words))


def listed(name: str) -> str:
    """The listed place this name spells or starts with, else an empty string."""
    key = fold(name)
    if key in SPELLINGS:
        return SPELLINGS[key]

    match = STARTS_WITH_LISTED.match(key)
    return SPELLINGS[match.group(1)] if match else ""


def tidy(piece: str) -> str:
    """One piece without postal code, area words and stray punctuation; empty when it is not a place."""
    name = " ".join(piece.split()).strip(" .,-–—")
    name = AROUND.sub("", POSTCODE.sub("", name)).strip(" .,-–—")
    return "" if NOT_A_PLACE.match(name) else name


def named(piece: str) -> list[tuple[str, bool]]:
    """The places one piece names, each as (name shown, whether it is a listed place)."""
    name = tidy(piece)
    if not name:
        return []

    if fold(name) in FIXED:
        return [(place, True) for place in FIXED[fold(name)]]
    if place := listed(name):
        return [(place, True)]
    return [(title_case(name) if name.isupper() or name.islower() else name, False)]


def without_notes(posted: str) -> str:
    return WORK_MODE.sub(" ", BRACKETS.sub(" ", posted))


def alternatives(part: str) -> list[str]:
    """The places one part offers, unsplit when the whole part is a listed name ("Castilla y León")."""
    return [part] if fold(tidy(part)) in SPELLINGS else ALTERNATIVES.split(part)


def cities_first(names: list[str]) -> list[str]:
    """Drop repeats and keep the smallest kind named: the cities, else the first region, else the countries."""
    names = list(dict.fromkeys(names))
    if cities := [name for name in names if name not in AREAS]:
        return cities
    return [name for name in names if name in REGIONS][:1] or names


def places_in_job_location(posted: str) -> list[str]:
    """Places a job ad names, empty when it names none.

    Between semicolons, the place is the first comma part that is not a country or region
    ("Madrid, Community of Madrid, Spain"), or the last one when the list starts with the
    country ("United Kingdom, Cambridgeshire, Cambridge"). It may offer alternatives
    ("Oslo or Trondheim"). After the first place, a piece counts only when it is a listed
    place, because the rest are mostly notes: "London - Deliveroo".
    """
    whole = fold(" ".join(posted.split()))
    if whole in FIXED:
        return list(FIXED[whole])

    found: list[tuple[str, bool]] = []
    for chunk in without_notes(posted).split(";"):
        parts = [part for part in chunk.split(",") if tidy(part)]
        local = [part for part in parts if listed(tidy(part)) not in AREAS]
        starts_large = bool(local) and listed(tidy(parts[0])) in AREAS
        heads = [local[-1] if starts_large else local[0]] if local else parts
        found += [place for head in heads for piece in alternatives(head) for place in named(piece)]

    return cities_first([name for i, (name, is_listed) in enumerate(found) if is_listed or i == 0])


def places_in_city_cell(cell: str) -> list[str]:
    """Places in a catalogue City cell. The cell is a list of cities, so every piece counts."""
    pieces = [piece for part in without_notes(cell).split(",") for piece in alternatives(part)]
    return cities_first([name for piece in pieces for name, _ in named(piece)])


if __name__ == "__main__":  # try values: python3 places.py "80331 München" "Leuven, Gent"
    for value in sys.argv[1:]:
        print(f"{value!r} -> {places_in_job_location(value)}")
