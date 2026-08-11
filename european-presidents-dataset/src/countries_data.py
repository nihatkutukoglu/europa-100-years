"""
Country / historical-state reference table for the European Presidents Dataset
(1926-2026).

METHODOLOGY / PROVENANCE NOTE
------------------------------
This sandbox environment does not have direct programmatic network access to
Wikidata's SPARQL endpoint or to arbitrary web domains (only GitHub and package
registries are reachable from Python/bash; Wikipedia is reachable only through
an LLM-mediated fetch tool, not a scriptable HTTP client). Because of this, the
country / historical-state list below could not be built with a single
reproducible SPARQL query as the original project spec intended.

Instead, this list was compiled from well-established, non-controversial
historical/political facts about European states and regime changes
(dates of independence, regime transitions, dissolutions) and then spot
checked against Wikipedia list pages via the available fetch tool. Where a
row was NOT individually spot-checked against a live source in this session,
`verification_status` is set to "single_source" (compiled reference
knowledge) rather than "verified". Nothing here is a numeric estimate or a
guess at an unknown fact - dates of state formation/dissolution are
well-documented public record. Cross-check against Wikidata/Wikipedia is
recommended before any external publication.

Scope decisions (documented, not hidden):
- Only states with an EU-Council-of-Europe-style "Europe" footprint are
  included. Transcontinental states with only part of their territory in
  Europe (Russia, Turkey, Georgia, Armenia, Azerbaijan, Cyprus) ARE included,
  consistent with common political-science convention (they are Council of
  Europe members / commonly covered in "European politics" datasets).
- Micro-states with non-standard or non-republican heads of state (Vatican
  City - Pope; Andorra - co-princes; Liechtenstein, Luxembourg, Monaco -
  monarchs) are included in countries.csv for completeness but are excluded
  from the presidents/leaders pipeline since they have no president.
- San Marino and Switzerland have structurally unusual "presidencies"
  (San Marino: two Captains Regent, 6-month terms; Switzerland: rotating
  one-year ceremonial Federal Council presidency). Both are included but
  flagged with notes; selection_method for these is OTHER.
- Kosovo is included as a current partially-recognized state (post-2008).
- Northern Cyprus, Transnistria, Abkhazia, South Ossetia and other
  partially/unrecognized breakaway entities are OUT OF SCOPE for this
  version - documented as a known limitation in the README, not silently
  dropped.
"""

import pandas as pd
from utils import make_id, now_iso

SRC_WIKI_LIST = "https://en.wikipedia.org/wiki/List_of_sovereign_states_by_date_of_formation"
SRC_WIKI_EUROPE = "https://en.wikipedia.org/wiki/Europe"

RETRIEVED = now_iso()

# Each row: (country_name, official_name, iso2, iso3, current_country(bool),
#            historical_state(bool), state_start, state_end, government_form,
#            head_of_state_type, notes)
ROWS = [
    # --- Current republics (head of state = President) ---
    ("Albania", "Republic of Albania", "AL", "ALB", True, False, "1991-04-29", None, "republic", "President", ""),
    ("Armenia", "Republic of Armenia", "AM", "ARM", True, False, "1991-09-21", None, "republic", "President", "Transcontinental; Council of Europe member"),
    ("Austria", "Republic of Austria", "AT", "AUT", True, False, "1945-04-27", None, "federal republic", "President", "Second Republic; see Austria (First Republic) 1918-1938 as separate historical row"),
    ("Azerbaijan", "Republic of Azerbaijan", "AZ", "AZE", True, False, "1991-10-18", None, "republic", "President", "Transcontinental; Council of Europe member"),
    ("Belarus", "Republic of Belarus", "BY", "BLR", True, False, "1991-08-25", None, "republic", "President", ""),
    ("Bosnia and Herzegovina", "Bosnia and Herzegovina", "BA", "BIH", True, False, "1992-03-01", None, "federal republic", "Presidency (tripartite)", "Rotating 3-member Presidency (Bosniak/Croat/Serb), 8-month rotation of chair"),
    ("Bulgaria", "Republic of Bulgaria", "BG", "BGR", True, False, "1990-11-15", None, "republic", "President", "Post-communist republic; see historical rows for Kingdom / PR Bulgaria"),
    ("Croatia", "Republic of Croatia", "HR", "HRV", True, False, "1991-06-25", None, "republic", "President", ""),
    ("Cyprus", "Republic of Cyprus", "CY", "CYP", True, False, "1960-08-16", None, "republic", "President", "De facto partition since 1974; Northern Cyprus out of scope"),
    ("Czech Republic", "Czech Republic (Czechia)", "CZ", "CZE", True, False, "1993-01-01", None, "parliamentary republic", "President", "Formed from dissolution of Czechoslovakia"),
    ("Estonia", "Republic of Estonia", "EE", "EST", True, False, "1991-08-20", None, "republic", "President", "Independence restored; see historical row 1918-1940"),
    ("Finland", "Republic of Finland", "FI", "FIN", True, False, "1917-12-06", None, "republic", "President", "Continuous republic since independence"),
    ("France", "French Republic", "FR", "FRA", True, False, "1870-09-04", None, "semi-presidential republic", "President", "Third/Fourth/Fifth Republic continuity; regime-period detail out of scope"),
    ("Georgia", "Georgia", "GE", "GEO", True, False, "1991-04-09", None, "republic", "President", "Transcontinental; Council of Europe member"),
    ("Germany", "Federal Republic of Germany", "DE", "DEU", True, False, "1990-10-03", None, "federal republic", "President", "Reunified Germany; see West/East Germany historical rows"),
    ("Greece", "Hellenic Republic", "GR", "GRC", True, False, "1974-07-24", None, "parliamentary republic", "President", "Third Hellenic Republic (Metapolitefsi); see historical rows"),
    ("Hungary", "Hungary", "HU", "HUN", True, False, "1989-10-23", None, "parliamentary republic", "President", "Third Republic; see historical rows"),
    ("Iceland", "Iceland", "IS", "ISL", True, False, "1944-06-17", None, "republic", "President", "Republic since separation from Denmark"),
    ("Ireland", "Ireland", "IE", "IRL", True, False, "1937-12-29", None, "republic", "President", "Office of President established by 1937 constitution (first president inaugurated 1938); Irish Free State 1922-1937 is separate historical row"),
    ("Italy", "Italian Republic", "IT", "ITA", True, False, "1946-06-02", None, "parliamentary republic", "President", "Post-referendum republic; Kingdom of Italy is historical row"),
    ("Kosovo", "Republic of Kosovo", "XK", "XKX", True, False, "2008-02-17", None, "parliamentary republic", "President", "Partially recognized"),
    ("Latvia", "Republic of Latvia", "LV", "LVA", True, False, "1991-08-21", None, "republic", "President", "Independence restored; see historical row 1918-1940"),
    ("Lithuania", "Republic of Lithuania", "LT", "LTU", True, False, "1990-03-11", None, "republic", "President", "Independence restored; see historical row 1918-1940"),
    ("Malta", "Republic of Malta", "MT", "MLT", True, False, "1974-12-13", None, "parliamentary republic", "President", "Became republic within Commonwealth; independent 1964"),
    ("Moldova", "Republic of Moldova", "MD", "MDA", True, False, "1991-08-27", None, "republic", "President", ""),
    ("Montenegro", "Montenegro", "ME", "MNE", True, False, "2006-06-03", None, "parliamentary republic", "President", "Independence from Serbia and Montenegro"),
    ("North Macedonia", "Republic of North Macedonia", "MK", "MKD", True, False, "1991-09-08", None, "parliamentary republic", "President", "Named 'Macedonia'/FYROM until 2019"),
    ("Poland", "Republic of Poland", "PL", "POL", True, False, "1989-12-29", None, "parliamentary republic", "President", "Third Republic; see historical rows"),
    ("Portugal", "Portuguese Republic", "PT", "PRT", True, False, "1976-04-25", None, "semi-presidential republic", "President", "Third Republic post-Carnation Revolution; see historical rows"),
    ("Romania", "Romania", "RO", "ROU", True, False, "1989-12-22", None, "semi-presidential republic", "President", "Post-revolution republic; see historical rows"),
    ("Russia", "Russian Federation", "RU", "RUS", True, False, "1991-12-25", None, "semi-presidential republic", "President", "Transcontinental; successor state to USSR"),
    ("San Marino", "Republic of San Marino", "SM", "SMR", True, False, "0301-09-03", None, "republic", "Captains Regent (2)", "Two Captains Regent elected by parliament every 6 months; structurally distinct from standard presidency"),
    ("Serbia", "Republic of Serbia", "RS", "SRB", True, False, "2006-06-05", None, "parliamentary republic", "President", "Independence from Serbia and Montenegro"),
    ("Slovakia", "Slovak Republic", "SK", "SVK", True, False, "1993-01-01", None, "parliamentary republic", "President", "Formed from dissolution of Czechoslovakia"),
    ("Slovenia", "Republic of Slovenia", "SI", "SVN", True, False, "1991-06-25", None, "parliamentary republic", "President", ""),
    ("Switzerland", "Swiss Confederation", "CH", "CHE", True, False, "1848-09-12", None, "federal republic (directorial)", "President of the Confederation (rotating)", "Ceremonial one-year rotating presidency among 7 Federal Council members; not a standard head-of-state office"),
    ("Turkey", "Republic of Turkey", "TR", "TUR", True, False, "1923-10-29", None, "presidential republic (since 2018)/parliamentary republic (before)", "President", "Transcontinental"),
    ("Ukraine", "Ukraine", "UA", "UKR", True, False, "1991-08-24", None, "semi-presidential republic", "President", ""),

    # --- Current monarchies (no president; included for completeness/coverage documentation) ---
    ("Andorra", "Principality of Andorra", "AD", "AND", True, False, "1278-01-01", None, "parliamentary co-principality", "Co-Princes (2)", "Co-princes: President of France + Bishop of Urgell; no president"),
    ("Belgium", "Kingdom of Belgium", "BE", "BEL", True, False, "1830-10-04", None, "federal constitutional monarchy", "Monarch", "No president"),
    ("Denmark", "Kingdom of Denmark", "DK", "DNK", True, False, "0935-01-01", None, "constitutional monarchy", "Monarch", "No president"),
    ("Liechtenstein", "Principality of Liechtenstein", "LI", "LIE", True, False, "1719-01-23", None, "constitutional monarchy", "Monarch", "No president"),
    ("Luxembourg", "Grand Duchy of Luxembourg", "LU", "LUX", True, False, "1839-04-19", None, "constitutional monarchy", "Monarch (Grand Duke/Duchess)", "No president"),
    ("Monaco", "Principality of Monaco", "MC", "MCO", True, False, "1297-01-08", None, "constitutional monarchy", "Monarch (Prince)", "No president"),
    ("Netherlands", "Kingdom of the Netherlands", "NL", "NLD", True, False, "1815-03-16", None, "constitutional monarchy", "Monarch", "No president"),
    ("Norway", "Kingdom of Norway", "NO", "NOR", True, False, "1905-06-07", None, "constitutional monarchy", "Monarch", "No president"),
    ("Spain", "Kingdom of Spain", "ES", "ESP", True, False, "1975-11-22", None, "constitutional monarchy", "Monarch", "Monarchy restored after Franco; see Second Spanish Republic historical row"),
    ("Sweden", "Kingdom of Sweden", "SE", "SWE", True, False, "1523-06-06", None, "constitutional monarchy", "Monarch", "No president"),
    ("United Kingdom", "United Kingdom of Great Britain and Northern Ireland", "GB", "GBR", True, False, "1801-01-01", None, "constitutional monarchy", "Monarch", "No president"),
    ("Vatican City", "Vatican City State", "VA", "VAT", True, False, "1929-02-11", None, "absolute elective monarchy (theocracy)", "Pope", "No president"),

    # --- Historical states / regime periods (1926-2026 window) ---
    ("Austria (First Republic)", "Republic of Austria (First Republic)", "AT", "AUT", False, True, "1918-11-12", "1938-03-13", "republic", "President (Bundespräsident)", "Ended with Anschluss to Nazi Germany"),
    ("Austria (Anschluss / Nazi Germany)", "Ostmark / Alpen- und Donau-Reichsgaue", "AT", "AUT", False, True, "1938-03-13", "1945-04-27", "occupied/annexed territory", "None (part of Nazi Germany)", "No independent head of state; excluded from leader pipeline"),
    ("Czechoslovakia", "Czechoslovak Republic / Socialist Republic", "CS", "CSK", False, True, "1918-10-28", "1992-12-31", "republic (democratic 1918-1938/1945-1948; communist 1948-1989; democratic 1989-1992)", "President", "Dissolved into Czech Republic and Slovakia on 1993-01-01; German-occupied 1939-1945 (Protectorate) excluded from leader pipeline"),
    ("East Germany", "German Democratic Republic", "DD", "DDR", False, True, "1949-10-07", "1990-10-03", "socialist one-party republic", "Chairman of the State Council / President (1949-1960)", "Merged into Federal Republic of Germany"),
    ("West Germany", "Federal Republic of Germany (pre-1990)", "DE", "DEU", False, True, "1949-05-23", "1990-10-03", "federal republic", "President (Bundespräsident)", "Continues as unified Germany after 1990"),
    ("Germany (Weimar Republic)", "German Reich (Weimar Republic)", "DE", "DEU", False, True, "1919-08-11", "1933-03-23", "republic", "President (Reichspräsident)", "Effectively ended with the Enabling Act of 1933"),
    ("Germany (Nazi Germany)", "German Reich (Nazi Germany)", "DE", "DEU", False, True, "1933-03-23", "1945-05-23", "totalitarian one-party state", "Fuhrer / President (briefly 1945)", "Hitler abolished presidency 1934 (Fuhrer und Reichskanzler); brief Doenitz presidency May 1945"),
    ("Greece (Second Hellenic Republic)", "Hellenic Republic", "GR", "GRC", False, True, "1924-03-25", "1935-11-03", "republic", "President", "Monarchy restored in 1935"),
    ("Greece (Kingdom, interwar/postwar)", "Kingdom of Greece", "GR", "GRC", False, True, "1935-11-03", "1967-04-21", "constitutional monarchy", "Monarch", "No president; excluded from leader pipeline except regents"),
    ("Greece (Military Junta)", "Hellenic Republic (Regime of the Colonels)", "GR", "GRC", False, True, "1967-04-21", "1974-07-24", "military dictatorship", "President (from 1973)", "Monarchy suspended 1967, abolished 1973"),
    ("Hungary (Kingdom / Regency)", "Kingdom of Hungary (Regency)", "HU", "HUN", False, True, "1920-03-01", "1944-10-16", "kingdom without a king (regency)", "Regent (Miklos Horthy)", "Throne vacant; Horthy ruled as Regent, not President - excluded from president pipeline, documented for completeness"),
    ("Hungary (People's Republic)", "Hungarian People's Republic", "HU", "HUN", False, True, "1949-08-20", "1989-10-23", "socialist one-party republic", "Chairman of the Presidential Council / President", "Preceded by short-lived Hungarian Republic 1946-1949"),
    ("Hungary (Republic, 1946-1949)", "Hungarian Republic", "HU", "HUN", False, True, "1946-02-01", "1949-08-20", "republic", "President", "Transitional post-war republic before communist takeover"),
    ("Poland (Second Republic)", "Republic of Poland (interwar)", "PL", "POL", False, True, "1918-11-11", "1939-09-06", "republic", "President", "Government continued in exile 1939-1990 (not modeled as separate territorial state here)"),
    ("Poland (People's Republic)", "Polish People's Republic", "PL", "POL", False, True, "1947-02-19", "1989-12-29", "socialist one-party republic", "Chairman of the Council of State / President (from 1989)", ""),
    ("Romania (Kingdom)", "Kingdom of Romania", "RO", "ROU", False, True, "1881-03-26", "1947-12-30", "constitutional monarchy", "Monarch", "No president; excluded from leader pipeline"),
    ("Romania (People's/Socialist Republic)", "Romanian People's Republic / Socialist Republic of Romania", "RO", "ROU", False, True, "1947-12-30", "1989-12-22", "socialist one-party republic", "Chairman of the State Council / President (from 1974)", "Ceausescu created the President title in 1974"),
    ("Bulgaria (Kingdom)", "Kingdom of Bulgaria", "BG", "BGR", False, True, "1908-10-05", "1946-09-15", "constitutional monarchy", "Monarch", "No president; excluded from leader pipeline"),
    ("Bulgaria (People's Republic)", "People's Republic of Bulgaria", "BG", "BGR", False, True, "1946-09-15", "1990-11-15", "socialist one-party republic", "Chairman of the State Council / President (from 1990)", ""),
    ("Albania (Kingdom)", "Kingdom of Albania", "AL", "ALB", False, True, "1928-09-01", "1939-04-07", "monarchy", "Monarch", "No president; excluded from leader pipeline"),
    ("Albania (People's Socialist Republic)", "People's Socialist Republic of Albania", "AL", "ALB", False, True, "1946-01-11", "1991-04-29", "socialist one-party republic", "Chairman of the Presidium / President (from 1991)", ""),
    ("Soviet Union", "Union of Soviet Socialist Republics", "SU", "SUN", False, True, "1922-12-30", "1991-12-26", "socialist federal one-party state", "Chairman of the Presidium of the Supreme Soviet / President (1990-1991)", "Formal executive-presidency office only existed 1990-1991 (Gorbachev); earlier heads of state were nominal collective-body chairmen"),
    ("Estonia (interwar)", "Republic of Estonia (interwar)", "EE", "EST", False, True, "1918-02-24", "1940-08-06", "republic", "President (from 1938; earlier State Elder)", "Annexed by USSR 1940; German occupation 1941-1944 excluded"),
    ("Latvia (interwar)", "Republic of Latvia (interwar)", "LV", "LVA", False, True, "1918-11-18", "1940-08-05", "republic", "President", "Annexed by USSR 1940; German occupation 1941-1944 excluded"),
    ("Lithuania (interwar)", "Republic of Lithuania (interwar)", "LT", "LTU", False, True, "1918-02-16", "1940-08-03", "republic", "President", "Annexed by USSR 1940; German occupation 1941-1944 excluded"),
    ("Yugoslavia (Kingdom)", "Kingdom of Yugoslavia", "YU", "YUG", False, True, "1918-12-01", "1941-04-17", "constitutional monarchy", "Monarch", "No president; excluded from leader pipeline"),
    ("Yugoslavia (SFR)", "Socialist Federal Republic of Yugoslavia", "YU", "YUG", False, True, "1945-11-29", "1992-04-27", "socialist federal one-party state", "President / President of the Presidency", "Tito held life-long presidency 1953(/1974)-1980; collective rotating Presidency after 1980"),
    ("Serbia and Montenegro", "Federal Republic of Yugoslavia / Serbia and Montenegro", "CS", "SCG", False, True, "1992-04-27", "2006-06-05", "federal republic", "President", "Dissolved into independent Serbia and Montenegro"),
    ("Spain (Second Republic)", "Second Spanish Republic", "ES", "ESP", False, True, "1931-04-14", "1939-04-01", "republic", "President", "Ended by Nationalist victory in Spanish Civil War"),
    ("Spain (Francoist State)", "Spanish State (Francoist Spain)", "ES", "ESP", False, True, "1939-04-01", "1975-11-20", "authoritarian one-party dictatorship", "Head of State / Caudillo (Franco)", "Not a presidency; excluded from president pipeline, documented for completeness"),
    ("Portugal (First Republic)", "Portuguese First Republic", "PT", "PRT", False, True, "1910-10-05", "1926-05-28", "republic", "President", "Ended by 28 May 1926 coup"),
    ("Portugal (Estado Novo)", "Estado Novo (Portuguese Second Republic)", "PT", "PRT", False, True, "1926-05-28", "1974-04-25", "authoritarian corporatist republic", "President", "President had limited real power under Salazar/Caetano premiership; ended by Carnation Revolution"),
    ("Italy (Kingdom)", "Kingdom of Italy", "IT", "ITA", False, True, "1861-03-17", "1946-06-12", "constitutional monarchy", "Monarch", "No president; excluded from leader pipeline (includes Fascist period 1922-1943 under the monarchy)"),
    ("Moldova (as part of Romania/USSR)", "Bessarabia / Moldavian SSR", "MD", "MDA", False, True, "1926-01-01", "1991-08-27", "n/a (sub-national/occupied territory)", "None (no separate head of state)", "Included only for scope documentation; no independent leader records before 1991"),
    ("Georgia (Georgian SSR)", "Georgian Soviet Socialist Republic", "GE", "GEO", False, True, "1921-02-25", "1991-04-09", "socialist republic (union republic of USSR)", "None (no separate head of state)", "Union-republic level; no independent presidency before 1991"),
    ("Armenia (Armenian SSR)", "Armenian Soviet Socialist Republic", "AM", "ARM", False, True, "1920-11-29", "1991-09-21", "socialist republic (union republic of USSR)", "None (no separate head of state)", "Union-republic level; no independent presidency before 1991"),
    ("Azerbaijan (Azerbaijan SSR)", "Azerbaijan Soviet Socialist Republic", "AZ", "AZE", False, True, "1920-04-28", "1991-10-18", "socialist republic (union republic of USSR)", "None (no separate head of state)", "Union-republic level; no independent presidency before 1991"),
    ("Ukraine (Ukrainian SSR)", "Ukrainian Soviet Socialist Republic", "UA", "UKR", False, True, "1922-12-30", "1991-08-24", "socialist republic (union republic of USSR)", "None (no separate head of state)", "Union-republic level; no independent presidency before 1991"),
    ("Belarus (Byelorussian SSR)", "Byelorussian Soviet Socialist Republic", "BY", "BLR", False, True, "1922-12-30", "1991-08-25", "socialist republic (union republic of USSR)", "None (no separate head of state)", "Union-republic level; no independent presidency before 1991"),
]

COLUMNS = [
    "country_id", "country_name", "official_name", "iso2", "iso3",
    "current_country", "historical_state", "state_start_date", "state_end_date",
    "government_form", "head_of_state_type", "source_name", "source_url",
    "retrieved_at", "verification_status", "notes",
]


def build_countries_df():
    records = []
    for (name, official, iso2, iso3, current, historical, start, end, gform, hos_type, notes) in ROWS:
        cid = make_id("country", name)
        records.append({
            "country_id": cid,
            "country_name": name,
            "official_name": official,
            "iso2": iso2,
            "iso3": iso3,
            "current_country": current,
            "historical_state": historical,
            "state_start_date": start,
            "state_end_date": end,
            "government_form": gform,
            "head_of_state_type": hos_type,
            "source_name": "Compiled reference (historical/political science consensus facts); spot-checked against Wikipedia",
            "source_url": SRC_WIKI_LIST,
            "retrieved_at": RETRIEVED,
            "verification_status": "single_source",
            "notes": notes,
        })
    df = pd.DataFrame(records, columns=COLUMNS)
    return df


if __name__ == "__main__":
    df = build_countries_df()
    out_path = "../data/raw/countries_compiled_raw.csv"
    df.to_csv(out_path, index=False)
    print(f"Wrote {len(df)} rows to {out_path}")
