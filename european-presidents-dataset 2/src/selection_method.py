"""
Classifies selection_method for every presidential_terms_raw.csv row.

Allowed values (per project spec):
DIRECT_POPULAR_VOTE, PARLIAMENTARY_VOTE, ELECTORAL_COLLEGE, APPOINTED,
ACTING, SUCCESSION, OTHER, UNKNOWN

Approach: a country-level *default* constitutional selection method (which
may change over time within a country - handled with date cutoffs), overlaid
with row-level exceptions for specific documented irregular transitions
(coups, deaths-in-office triggering constitutional succession, post-coup
military installations, etc.). acting/interim rows are always ACTING
regardless of the underlying country default, since the project spec asks
these to be classified as ACTING/SUCCESSION rather than as if they were
ordinary elections.

This is compiled from general constitutional-law knowledge of each country's
presidential selection system, not from a per-row source citation - flagged
`verification_status='single_source'` throughout, consistent with the rest
of this pass.
"""

# country_key -> either a single method, or a list of (date_from, method) cutoffs
# (date_from inclusive, checked against term_start's year)
COUNTRY_DEFAULT = {
    "France": [(0, "ELECTORAL_COLLEGE"), (1965, "DIRECT_POPULAR_VOTE")],
    "Germany (Weimar Republic)": "DIRECT_POPULAR_VOTE",
    "Germany (Nazi Germany)": "OTHER",
    "West Germany": "ELECTORAL_COLLEGE",
    "Germany": "ELECTORAL_COLLEGE",
    "East Germany": "PARLIAMENTARY_VOTE",
    "Italy": "ELECTORAL_COLLEGE",
    "Austria (First Republic)": "PARLIAMENTARY_VOTE",
    "Austria": [(0, "PARLIAMENTARY_VOTE"), (1951, "DIRECT_POPULAR_VOTE")],
    "Finland": [(0, "ELECTORAL_COLLEGE"), (1994, "DIRECT_POPULAR_VOTE")],
    "Ireland": "DIRECT_POPULAR_VOTE",
    "Portugal (First Republic)": "PARLIAMENTARY_VOTE",
    "Portugal (Estado Novo)": "OTHER",
    "Portugal": "DIRECT_POPULAR_VOTE",
    "Greece (Second Hellenic Republic)": "PARLIAMENTARY_VOTE",
    "Greece (Military Junta)": "OTHER",
    "Greece": "PARLIAMENTARY_VOTE",
    "Turkey": [(0, "PARLIAMENTARY_VOTE"), (2014, "DIRECT_POPULAR_VOTE")],
    "Spain (Second Republic)": "ELECTORAL_COLLEGE",
    "Spain (Francoist State)": "APPOINTED",
    "Soviet Union": "PARLIAMENTARY_VOTE",
    "Russia": "DIRECT_POPULAR_VOTE",
    "Poland (Second Republic)": "ELECTORAL_COLLEGE",
    "Poland (People's Republic)": "PARLIAMENTARY_VOTE",
    "Poland": "DIRECT_POPULAR_VOTE",
    "Iceland": "DIRECT_POPULAR_VOTE",
    "Cyprus": "DIRECT_POPULAR_VOTE",
    "Malta": "PARLIAMENTARY_VOTE",
    "Czechoslovakia": "PARLIAMENTARY_VOTE",
    "Czech Republic": [(0, "PARLIAMENTARY_VOTE"), (2013, "DIRECT_POPULAR_VOTE")],
    "Slovakia": [(0, "PARLIAMENTARY_VOTE"), (1999, "DIRECT_POPULAR_VOTE")],
    "Hungary (Republic, 1946-1949)": "PARLIAMENTARY_VOTE",
    "Hungary (People's Republic)": "PARLIAMENTARY_VOTE",
    "Hungary": "PARLIAMENTARY_VOTE",
    "Romania (People's/Socialist Republic)": "PARLIAMENTARY_VOTE",
    "Romania": "DIRECT_POPULAR_VOTE",
    "Bulgaria (People's Republic)": "PARLIAMENTARY_VOTE",
    "Bulgaria": "DIRECT_POPULAR_VOTE",
    "Albania (People's Socialist Republic)": "PARLIAMENTARY_VOTE",
    "Albania": "PARLIAMENTARY_VOTE",
    "Yugoslavia (SFR)": "OTHER",
    "Serbia and Montenegro": "PARLIAMENTARY_VOTE",
    "Serbia": "DIRECT_POPULAR_VOTE",
    "Montenegro": "DIRECT_POPULAR_VOTE",
    "Croatia": [(0, "PARLIAMENTARY_VOTE"), (1992, "DIRECT_POPULAR_VOTE")],
    "Slovenia": "DIRECT_POPULAR_VOTE",
    "North Macedonia": "DIRECT_POPULAR_VOTE",
    "Bosnia and Herzegovina": "DIRECT_POPULAR_VOTE",
    "Estonia (interwar)": "PARLIAMENTARY_VOTE",
    "Estonia": "PARLIAMENTARY_VOTE",
    "Latvia (interwar)": "PARLIAMENTARY_VOTE",
    "Latvia": "PARLIAMENTARY_VOTE",
    "Lithuania (interwar)": "OTHER",
    "Lithuania": "DIRECT_POPULAR_VOTE",
    "Ukraine": "DIRECT_POPULAR_VOTE",
    "Belarus": [(0, "PARLIAMENTARY_VOTE"), (1994, "DIRECT_POPULAR_VOTE")],
    "Moldova": [(0, "DIRECT_POPULAR_VOTE"), (2000, "PARLIAMENTARY_VOTE"), (2016, "DIRECT_POPULAR_VOTE")],
    "Georgia": [(0, "DIRECT_POPULAR_VOTE")],
    "Armenia": [(0, "DIRECT_POPULAR_VOTE"), (2018, "PARLIAMENTARY_VOTE")],
    "Azerbaijan": "DIRECT_POPULAR_VOTE",
    "Kosovo": "PARLIAMENTARY_VOTE",
}

# Row-level exceptions: (country, leader_name, term_start) -> selection_method
ROW_EXCEPTIONS = {
    ("Germany (Nazi Germany)", "Karl Dönitz", "1945-04-30"): "SUCCESSION",
    ("Germany (Nazi Germany)", "Adolf Hitler", "1934-08-02"): "OTHER",
    ("Turkey", "Cemal Gürsel", "1961-10-26"): "APPOINTED",
    ("Turkey", "Kenan Evren", "1980-09-12"): "APPOINTED",
    ("Portugal", "António de Spínola", "1974-05-15"): "APPOINTED",
    ("Portugal", "Francisco da Costa Gomes", "1974-09-30"): "APPOINTED",
    ("Greece (Second Hellenic Republic)", "Theodoros Pangalos", "1926-01-03"): "OTHER",
    ("Greece (Military Junta)", "Georgios Papadopoulos", "1973-06-01"): "OTHER",
    ("Greece (Military Junta)", "Phaedon Gizikis", "1973-11-25"): "OTHER",
    ("Bulgaria", "Petar Mladenov", "1990-04-03"): "PARLIAMENTARY_VOTE",
    ("Bulgaria", "Zhelyu Zhelev", "1990-08-01"): "PARLIAMENTARY_VOTE",
    ("Lithuania (interwar)", "Antanas Smetona", "1926-12-19"): "OTHER",
    ("Georgia", "Zviad Gamsakhurdia", "1991-04-14"): "DIRECT_POPULAR_VOTE",
    ("Georgia", "Eduard Shevardnadze", "1995-11-26"): "DIRECT_POPULAR_VOTE",
    ("Yugoslavia (SFR)", "Josip Broz Tito", "1953-01-14"): "PARLIAMENTARY_VOTE",
    ("Yugoslavia (SFR)", "collective rotating presidency", "1980-05-15"): "OTHER",
    ("Estonia (interwar)", "Konstantin Päts", "1938-04-24"): "OTHER",
    ("Poland (Second Republic)", "Ignacy Mościcki", "1926-06-04"): "ELECTORAL_COLLEGE",
    ("Ukraine", "Volodymyr Zelenskyy", "2019-05-20"): "DIRECT_POPULAR_VOTE",
}


def _year(date_str):
    if date_str is None:
        return None
    try:
        return int(str(date_str)[:4])
    except (ValueError, TypeError):
        return None


def classify_row(country, leader_name, term_start, acting, interim, office_title, notes):
    # acting/interim rows are always ACTING (project spec: don't treat these as elections)
    if acting or interim:
        return "ACTING"
    if isinstance(notes, str) and ("died in office" in notes.lower() or "resigned" in notes.lower()):
        pass  # a death/resignation of the PREVIOUS holder can trigger SUCCESSION for the NEXT row,
              # but that logic is handled by looking at whether this row's own entry into office
              # was via succession - captured via exceptions/office_title heuristics below, not here.

    key = (country, leader_name, str(term_start))
    if key in ROW_EXCEPTIONS:
        return ROW_EXCEPTIONS[key]

    if "chairman of the state council" in str(office_title).lower() or \
       "chairman of the presidium" in str(office_title).lower() or \
       "chairman of the council of state" in str(office_title).lower():
        return "PARLIAMENTARY_VOTE"

    default = COUNTRY_DEFAULT.get(country)
    if default is None:
        return "UNKNOWN"
    if isinstance(default, str):
        return default
    # list of (year_from, method) cutoffs, sorted ascending
    y = _year(term_start)
    method = default[0][1]
    for year_from, m in default:
        if y is not None and y >= year_from:
            method = m
    return method


def add_selection_method(terms_df):
    terms_df = terms_df.copy()
    terms_df["selection_method"] = terms_df.apply(
        lambda r: classify_row(
            r["country"], r["leader_name"], r["term_start"],
            r["acting"], r["interim"], r["office_title"], r.get("notes"),
        ),
        axis=1,
    )
    return terms_df
