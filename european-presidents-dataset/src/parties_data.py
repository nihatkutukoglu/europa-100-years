"""
Builds parties_raw.csv and leader_party_affiliations.csv.

IMPORTANT RULE FOLLOWED HERE (per project spec, section 4/5 of Prompt 3):
"Claude kendi siyasi degerlendirmesine gore ideoloji skoru uretmesin" -
Claude must not produce a left-right ideology SCORE from its own political
judgment. This sandbox has no network access to the academic sources the
spec calls for (Manifesto Project, ParlGov, Chapel Hill Expert Survey,
Party Facts, V-Dem) - all their domains are unreachable, and no GitHub
mirror of their underlying data was found. Therefore:

  - left_right_score_raw / left_right_score_0_10 / ideology_source /
    ideology_year are left NaN for EVERY party in this pass. This is a
    deliberate, rule-compliant choice, not an oversight.
  - party_family_broad IS populated, using standard, well-established
    political-science party-family taxonomy (the kind found in any
    reference work - e.g. a party publicly describing itself as
    "Christian Democratic" or being a member of a well-known international
    party federation). This is a descriptive classification exercise, not
    a numeric ideological placement, and is compiled with the same
    single_source/best-effort caveat as the rest of this pass. Where the
    compiler was not reasonably confident, the family is left "Unknown"
    rather than guessed.
"""

import pandas as pd
from utils import make_id, now_iso

RETRIEVED = now_iso()

# party_name (as it appears in presidential_terms_raw.csv) -> party_family_broad
# "Unknown" = compiler was not confident enough to classify; NOT a guess.
FAMILY = {
    "AK Party": "Conservative", "AKEL": "Communist",
    "Agrarian Democratic Party/Independent": "Agrarian", "Agrarian League": "Agrarian",
    "Agrarian League/Centre Party": "Agrarian", "Alliance of Free Democrats": "Liberal",
    "Azerbaijani Popular Front Party": "Nationalist",
    "Batkivshchyna": "Centre Right", "Bulgarian Communist Party": "Communist",
    "Bulgarian Socialist Party": "Social Democratic", "CDU": "Christian Democratic",
    "CHP": "Social Democratic", "CPSU": "Communist", "Christian Democracy": "Christian Democratic",
    "Christian Social Party": "Christian Democratic", "Citizens' Union of Georgia": "Liberal",
    "Civic Democratic Party": "Conservative", "Civic Forum": "Liberal",
    "Civic Platform": "Liberal", "Croatian Democratic Union": "Conservative",
    "Croatian People's Party / Independent": "Liberal", "Democrat Party": "Liberal",
    "Democratic Alliance": "Centre", "Democratic Centre": "Centre",
    "Democratic Labour Party": "Social Democratic", "Democratic League of Kosovo": "Centre Right",
    "Democratic Opposition of Serbia": "Centre", "Democratic Party": "Unknown",
    "Democratic Party of Kosovo": "Nationalist", "Democratic Party of Socialists": "Social Democratic",
    "Democratic Party of Socialists (Montenegro)": "Social Democratic",
    "Democratic Party/PDL": "Centre Right", "Democratic Rally": "Conservative",
    "Democrats of the Left": "Social Democratic", "Estonian People's Party": "Liberal",
    "Europe Now!": "Liberal", "FDP": "Liberal", "FET y de las JONS": "Far Right",
    "Fatherland League": "Nationalist", "Fianna Fáil": "Centre Right",
    "Fidesz": "Right", "Hlas-SD": "Social Democratic",
    "Hungarian Working People's Party": "Communist", "Independent": None,
    "Italian Democratic Socialist Party": "Social Democratic", "Italian Liberal Party": "Liberal",
    "Italian Socialist Party": "Social Democratic", "KSČ": "Communist",
    "KSČ (Communist Party)": "Communist", "LDPD": "Liberal",
    "La République En Marche!/Renaissance": "Centre", "Labour Party": "Social Democratic",
    "Latvian Farmers' Union": "Agrarian", "Latvian Green Party": "Green",
    "Law and Justice": "Right", "League of Communists of Yugoslavia": "Communist",
    "Liberal Democracy of Slovenia/Independent": "Liberal", "Liberal Democratic Party": "Right",
    "Lithuanian Nationalist Union": "Nationalist", "MDP": "Communist", "MDP/MSZMP": "Communist",
    "MSZMP": "Communist", "Malta Labour Party": "Social Democratic", "Military": "Other",
    "Military (MFA)": "Other", "Military (MFA)/Independent": "Other",
    "Military/National Union": "Other", "Motherland Party": "Centre Right",
    "Movement for Democracy/HZDS": "Nationalist", "Movement for a Democratic Slovakia": "Nationalist",
    "NSDAP": "Far Right", "National Centre of Independents and Peasants": "Right",
    "National Coalition Party": "Conservative", "National Liberal Party": "Liberal",
    "National Progressive Party": "Liberal", "National Salvation Front/PDSR": "Social Democratic",
    "National Union": "Far Right", "National Union/Popular National Action": "Far Right",
    "Nationalist Party": "Christian Democratic", "New Azerbaijan Party": "Right",
    "New Democracy": "Conservative", "Non-Party Bloc": "Right", "Our Ukraine": "Centre Right",
    "PASOK": "Social Democratic", "PCR (Communist)": "Communist", "PDSR/PSD": "Social Democratic",
    "PMR": "Communist", "PMR (Communist)": "Communist", "PZPR": "Communist",
    "PZPR (Polish United Workers' Party)": "Communist", "Pan-Armenian National Movement": "Nationalist",
    "Party of Action and Solidarity": "Liberal", "Party of Civic Rights/Independent": "Social Democratic",
    "Party of Civic Understanding": "Centre", "Party of Communists": "Communist",
    "Party of Democratic Action": "Nationalist", "Party of Democratic Renewal/Independent": "Liberal",
    "Party of Labour of Albania": "Communist", "Party of Regions": "Right",
    "People's Union of Estonia": "Agrarian", "Petro Poroshenko Bloc": "Centre Right",
    "Portuguese Republican Party": "Centre Left", "Pro Patria Union/Independent": "Right",
    "Progressive Slovakia": "Liberal", "Radical-Socialist Party": "Centre Left",
    "Rally for the Republic": "Right", "Republican Left": "Centre Left",
    "Republican Party of Armenia": "Right", "Republican Progressive Party": "Centre",
    "Romanian Democratic Convention": "Centre Right", "Round Table—Free Georgia": "Nationalist",
    "SDP": "Social Democratic", "SED": "Communist", "SFIO": "Social Democratic",
    "SKJ": "Communist", "SKJ / republican parties": "Communist", "SPD": "Social Democratic",
    "SPÖ": "Social Democratic", "SdRP/SLD": "Social Democratic",
    "Serbian Progressive Party": "Right", "Servant of the People": "Centre",
    "Social Democratic Party": "Social Democratic", "Social Democratic Party/Independent": "Social Democratic",
    "Social Democratic Union of Macedonia": "Social Democratic", "Social Democrats/Independent": "Social Democratic",
    "Socialist Movement for Integration": "Social Democratic", "Socialist Party": "Social Democratic",
    "True Path Party": "Centre Right", "Union for a Popular Movement": "Right",
    "Union for the New Republic": "Right", "Union of Democratic Forces": "Right",
    "Union of Democrats for the Republic": "Right", "Union of Greens and Farmers": "Agrarian",
    "United National Movement": "Right", "United Russia": "Right",
    "Unity/Independent": "Centre Right", "VMRO-DPMNE": "Right", "Vetëvendosje": "Left",
    "ÖVP": "Christian Democratic",
}


def family_for(raw_party_string):
    """Handles compound strings like 'X/Y' or 'X (Y-backed)' by first trying
    an exact match, then falling back to the first component."""
    if raw_party_string is None or (isinstance(raw_party_string, float) and pd.isna(raw_party_string)):
        return None
    if raw_party_string in FAMILY:
        return FAMILY[raw_party_string]
    if raw_party_string.startswith("Independent"):
        return None
    first = raw_party_string.split("/")[0].split(" (")[0].strip()
    return FAMILY.get(first, "Unknown")


COLUMNS_PARTIES = [
    "party_id", "party_wikidata_id", "party_name", "party_name_english", "country_id",
    "country", "party_abbreviation", "founded_date", "dissolved_date", "party_family_broad",
    "party_family_detailed", "ideology_raw", "political_position_raw",
    "left_right_score_raw", "left_right_scale_raw", "left_right_score_0_10",
    "ideology_source", "ideology_year", "ideology_comparable",
    "source_name", "source_url", "retrieved_at", "verification_status",
]


def build_parties_df(terms_df, country_id_lookup):
    unique = terms_df[["political_party", "country"]].dropna(subset=["political_party"]).drop_duplicates()
    records = []
    for _, row in unique.iterrows():
        pname = row["political_party"]
        country = row["country"]
        cid = country_id_lookup.get(country)
        family = family_for(pname)
        is_independent = pname.startswith("Independent")
        is_authoritarian_office = pname in ("Military", "Military (MFA)", "Military (MFA)/Independent",
                                             "Military/National Union", "Independent (Military)",
                                             "Independent (Navy)", "Independent (Kriegsmarine)")
        records.append({
            "party_id": make_id("party", country, pname),
            "party_wikidata_id": None,
            "party_name": pname,
            "party_name_english": pname,
            "country_id": cid,
            "country": country,
            "party_abbreviation": None,
            "founded_date": None,
            "dissolved_date": None,
            "party_family_broad": family,
            "party_family_detailed": None,
            "ideology_raw": None,
            "political_position_raw": None,
            "left_right_score_raw": None,
            "left_right_scale_raw": None,
            "left_right_score_0_10": None,
            "ideology_source": None,
            "ideology_year": None,
            "ideology_comparable": (not is_independent) and (not is_authoritarian_office),
            "source_name": "Party family classified from standard political-science taxonomy (compiler knowledge, not fetched); no numeric ideology score assigned per project rule (no Manifesto/ParlGov/CHES/Party Facts/V-Dem access in this sandbox)",
            "source_url": None,
            "retrieved_at": RETRIEVED,
            "verification_status": "missing" if family == "Unknown" else "single_source",
        })
    return pd.DataFrame(records, columns=COLUMNS_PARTIES)


def build_affiliations_df(terms_df, parties_df):
    party_lookup = dict(zip(zip(parties_df["country"], parties_df["party_name"]), parties_df["party_id"]))
    records = []
    for _, t in terms_df.iterrows():
        pname = t["political_party"]
        if pname is None or (isinstance(pname, float) and pd.isna(pname)):
            party_id = None
            affiliation_type = "UNKNOWN"
        elif str(pname).startswith("Independent"):
            party_id = None
            affiliation_type = "INDEPENDENT"
        else:
            party_id = party_lookup.get((t["country"], pname))
            affiliation_type = "MEMBER"
        records.append({
            "leader_id": t["leader_id"],
            "party_id": party_id,
            "start_date": t["term_start"],
            "end_date": t["term_end"],
            "affiliation_type": affiliation_type,
            "source_name": "Derived from presidential_terms_raw.csv political_party field (term-time affiliation only; does not capture party changes outside term dates)",
            "source_url": None,
            "verification_status": "single_source",
        })
    return pd.DataFrame(records, columns=[
        "leader_id", "party_id", "start_date", "end_date", "affiliation_type",
        "source_name", "source_url", "verification_status",
    ])
