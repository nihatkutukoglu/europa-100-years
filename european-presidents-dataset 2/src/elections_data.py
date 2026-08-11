"""
Builds presidential_elections_raw.csv and term_election_map.csv.

METHODOLOGY
-----------
For every presidential_terms_raw.csv row classified as something other than
ACTING or SUCCESSION (see selection_method.py), an election/selection-event
record is created linking to that term. Two tiers of data richness:

1. VOTE_DATA (below): a curated set of elections where the compiler has high
   confidence in the actual vote share / turnout numbers (well-documented,
   widely reported results - mostly 21st-century direct elections in major
   European democracies). These rows carry real votes_received / vote_share
   / turnout / runner-up data, with the runner-up added as a second
   candidate row.
2. All other elections: an election record IS created (so term_election_map
   coverage is high and selection_method is never silently dropped), but
   votes_received / vote_share / turnout / registered_voters are left NaN
   rather than guessed, per the project's core rule. This applies to most
   pre-21st-century elections and most parliamentary/electoral-college
   selections (where "vote share" of the whole electorate is not the
   relevant concept anyway - parliament_votes_received would be the right
   field, also left NaN here since exact legislative tallies were not
   independently confirmed in this pass).

verification_status: 'single_source' for VOTE_DATA rows (recalled from
well-known public reporting, not re-fetched/cross-checked in this session);
'missing' for the numeric fields on placeholder rows (election OCCURRED and
is correctly classified, but vote totals were not obtained in this pass).
"""

import pandas as pd
from utils import make_id, now_iso

RETRIEVED = now_iso()

# (country, winner_name, term_start) -> dict of real, high-confidence data
VOTE_DATA = {
    ("France", "Emmanuel Macron", "2017-05-14"): dict(
        round1_date="2017-04-23", round2_date="2017-05-07",
        winner_share=66.1, runner_up="Marine Le Pen", runner_up_share=33.9,
        turnout=74.6, rounds=2),
    ("France", "Emmanuel Macron", "2017-05-14b"): None,  # placeholder unused
    ("France", "François Hollande", "2012-05-15"): dict(
        round1_date="2012-04-22", round2_date="2012-05-06",
        winner_share=51.6, runner_up="Nicolas Sarkozy", runner_up_share=48.4,
        turnout=80.4, rounds=2),
    ("France", "Nicolas Sarkozy", "2007-05-16"): dict(
        round1_date="2007-04-22", round2_date="2007-05-06",
        winner_share=53.1, runner_up="Ségolène Royal", runner_up_share=46.9,
        turnout=83.97, rounds=2),
    ("France", "Jacques Chirac", "1995-05-17"): dict(
        round1_date="1995-04-23", round2_date="1995-05-07",
        winner_share=52.6, runner_up="Lionel Jospin", runner_up_share=47.4,
        turnout=79.7, rounds=2),
    ("France", "François Mitterrand", "1981-05-21"): dict(
        round1_date="1981-04-26", round2_date="1981-05-10",
        winner_share=51.8, runner_up="Valéry Giscard d'Estaing", runner_up_share=48.2,
        turnout=85.9, rounds=2),

    ("Turkey", "Recep Tayyip Erdoğan", "2014-08-28"): dict(
        round1_date="2014-08-10", round2_date=None,
        winner_share=51.8, runner_up="Ekmeleddin İhsanoğlu", runner_up_share=38.4,
        turnout=74.1, rounds=1),

    ("Russia", "Vladimir Putin", "2012-05-07"): dict(
        round1_date="2012-03-04", round2_date=None,
        winner_share=63.6, runner_up="Gennady Zyuganov", runner_up_share=17.2,
        turnout=65.3, rounds=1),
    ("Russia", "Vladimir Putin", "2018-05-07"): dict(
        round1_date="2018-03-18", round2_date=None,
        winner_share=76.7, runner_up="Pavel Grudinin", runner_up_share=11.8,
        turnout=67.5, rounds=1),

    ("Poland", "Andrzej Duda", "2015-08-06"): dict(
        round1_date="2015-05-10", round2_date="2015-05-24",
        winner_share=51.6, runner_up="Bronisław Komorowski", runner_up_share=48.4,
        turnout=55.3, rounds=2),
    ("Poland", "Bronisław Komorowski", "2010-08-06"): dict(
        round1_date="2010-06-20", round2_date="2010-07-04",
        winner_share=53.0, runner_up="Jarosław Kaczyński", runner_up_share=47.0,
        turnout=55.3, rounds=2),

    ("Austria", "Alexander Van der Bellen", "2017-01-26"): dict(
        round1_date="2016-04-24", round2_date="2016-12-04",
        winner_share=53.8, runner_up="Norbert Hofer", runner_up_share=46.2,
        turnout=74.2, rounds=2, notes="Original May 2016 runoff annulled by Constitutional Court; result confirmed in re-run December 2016"),

    ("Ireland", "Michael D. Higgins", "2011-11-11"): dict(
        round1_date="2011-10-27", round2_date=None,
        winner_share=39.6, runner_up="Seán Gallagher", runner_up_share=28.5,
        turnout=56.3, rounds=1, notes="Irish PR-STV system; first-preference share shown"),

    ("Ukraine", "Volodymyr Zelenskyy", "2019-05-20"): dict(
        round1_date="2019-03-31", round2_date="2019-04-21",
        winner_share=73.2, runner_up="Petro Poroshenko", runner_up_share=24.5,
        turnout=62.1, rounds=2),

    ("Serbia", "Aleksandar Vučić", "2017-05-31"): dict(
        round1_date="2017-04-02", round2_date=None,
        winner_share=55.1, runner_up="Saša Janković", runner_up_share=16.4,
        turnout=54.4, rounds=1),
}

COLUMNS = [
    "election_id", "country_id", "country", "election_date", "election_year",
    "election_type", "selection_method", "round", "candidate_leader_id",
    "candidate_name", "candidate_party", "candidate_party_id", "votes_received",
    "vote_share", "total_valid_votes", "total_votes_cast", "registered_voters",
    "turnout", "won", "runner_up", "runner_up_vote_share", "source_name",
    "source_url", "retrieved_at", "verification_status", "notes",
]


def build_elections_and_map(terms_df, country_id_lookup):
    election_rows = []
    map_rows = []

    for _, term in terms_df.iterrows():
        sm = term["selection_method"]
        if sm in ("ACTING", "SUCCESSION"):
            continue  # not modeled as an election per project spec

        country = term["country"]
        winner = term["leader_name"]
        start = term["term_start"]
        cid = term["country_id"]
        key = (country, winner, start)
        vd = VOTE_DATA.get(key)

        eid = make_id("election", country, winner, start)
        election_type = "presidential"
        election_year = str(start)[:4] if start else None

        if vd:
            # winner row
            election_rows.append({
                "election_id": eid, "country_id": cid, "country": country,
                "election_date": vd.get("round2_date") or vd.get("round1_date"),
                "election_year": election_year, "election_type": election_type,
                "selection_method": sm, "round": vd.get("rounds"),
                "candidate_leader_id": term["leader_id"], "candidate_name": winner,
                "candidate_party": term["political_party"], "candidate_party_id": None,
                "votes_received": None, "vote_share": vd["winner_share"],
                "total_valid_votes": None, "total_votes_cast": None,
                "registered_voters": None, "turnout": vd.get("turnout"),
                "won": True, "runner_up": vd.get("runner_up"),
                "runner_up_vote_share": vd.get("runner_up_share"),
                "source_name": "Compiled from well-known, widely-reported official election results (recalled, not re-fetched in this session)",
                "source_url": "https://en.wikipedia.org/wiki/" + country.split(" (")[0].replace(" ", "_") + "n_presidential_election",
                "retrieved_at": RETRIEVED, "verification_status": "single_source",
                "notes": vd.get("notes", ""),
            })
            # runner-up row (candidate_leader_id unknown - not in our leader roster necessarily)
            if vd.get("runner_up"):
                election_rows.append({
                    "election_id": eid, "country_id": cid, "country": country,
                    "election_date": vd.get("round2_date") or vd.get("round1_date"),
                    "election_year": election_year, "election_type": election_type,
                    "selection_method": sm, "round": vd.get("rounds"),
                    "candidate_leader_id": None, "candidate_name": vd["runner_up"],
                    "candidate_party": None, "candidate_party_id": None,
                    "votes_received": None, "vote_share": vd.get("runner_up_share"),
                    "total_valid_votes": None, "total_votes_cast": None,
                    "registered_voters": None, "turnout": vd.get("turnout"),
                    "won": False, "runner_up": None, "runner_up_vote_share": None,
                    "source_name": "Compiled from well-known, widely-reported official election results (recalled, not re-fetched in this session)",
                    "source_url": "https://en.wikipedia.org/wiki/" + country.split(" (")[0].replace(" ", "_") + "n_presidential_election",
                    "retrieved_at": RETRIEVED, "verification_status": "single_source",
                    "notes": "",
                })
            relationship = "re_elected_in" if term.get("_is_reelection") else "elected_in"
        else:
            electing_body = None
            if sm == "ELECTORAL_COLLEGE":
                electing_body = "Electoral college / special assembly (body not individually confirmed per-row in this pass)"
            elif sm == "PARLIAMENTARY_VOTE":
                electing_body = "National parliament/assembly"
            election_rows.append({
                "election_id": eid, "country_id": cid, "country": country,
                "election_date": start, "election_year": election_year,
                "election_type": election_type, "selection_method": sm, "round": None,
                "candidate_leader_id": term["leader_id"], "candidate_name": winner,
                "candidate_party": term["political_party"], "candidate_party_id": None,
                "votes_received": None, "vote_share": None, "total_valid_votes": None,
                "total_votes_cast": None, "registered_voters": None, "turnout": None,
                "won": True, "runner_up": None, "runner_up_vote_share": None,
                "source_name": "Selection method classified from constitutional/historical record; specific vote/tally figures not obtained in this pass",
                "source_url": None, "retrieved_at": RETRIEVED, "verification_status": "missing",
                "notes": f"electing_body={electing_body}" if electing_body else (
                    "APPOINTED - no election held" if sm == "APPOINTED" else ""),
            })
            relationship = "elected_in" if sm in ("DIRECT_POPULAR_VOTE", "PARLIAMENTARY_VOTE", "ELECTORAL_COLLEGE") else "appointed_after"

        map_rows.append({
            "term_id": term["term_id"], "election_id": eid, "leader_id": term["leader_id"],
            "relationship_type": relationship, "confidence": "high" if vd else "medium",
            "notes": "",
        })

    elections_df = pd.DataFrame(election_rows, columns=COLUMNS)
    map_df = pd.DataFrame(map_rows, columns=["term_id", "election_id", "leader_id", "relationship_type", "confidence", "notes"])
    return elections_df, map_df
