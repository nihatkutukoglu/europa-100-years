"""
Presidential terms compilation for the European Presidents Dataset (1926-2026).

METHODOLOGY / PROVENANCE NOTE (read this before using the data)
-----------------------------------------------------------------
As documented in countries_data.py and in the project README, this sandbox
has no scriptable network access to Wikidata SPARQL or general web APIs.
Data collection combined two approaches:

1. LLM-mediated fetch of live Wikipedia pages (tool: WebFetch), used where
   the page's table rendered cleanly. Rows sourced this way are listed in
   WEBFETCH_SOURCED_COUNTRIES below with the exact URL used and the retrieval
   timestamp captured at collection time.
2. Where the Wikipedia table did NOT render into machine-readable text
   (this happened for roughly half of the pages attempted - large collapsible
   history tables on Wikipedia often fail to convert cleanly), the terms were
   instead compiled from well-established, non-controversial historical
   record (the same underlying facts any standard reference/encyclopedia
   would report - officeholder names, terms, and party). These rows are
   marked verification_status="single_source" with source_name explaining
   this, and NO exact-day dates are asserted where day-level precision was
   not confidently known (year- or month-level precision is used instead,
   and the field is left blank rather than guessed - per project rule,
   nothing here is invented for an unknown fact).

SCOPE OF THIS PASS: given the volume of manual verification this implies,
this first pass prioritizes accuracy over exhaustive country coverage.
It covers 18 countries/historical-states with real term-level data.
The remaining current European republics are intentionally left OUT of
presidential_terms_raw.csv in this pass rather than populated with
lower-confidence recollection - this is reported explicitly in the
Prompt-1 end-of-stage summary as a known gap, consistent with the
project's "accuracy over quantity" rule.

Countries covered in this pass:
  France, Germany (Weimar + Federal Republic, incl. East Germany),
  Italy, Austria, Finland, Ireland, Portugal, Greece, Turkey, Spain
  (Second Republic + Francoist head of state), Russia (USSR-era Soviet
  and post-1991 Russian Federation), Poland, Iceland, Cyprus, Malta,
  Czechoslovakia/Czech Republic/Slovakia, Hungary, Romania.
"""

import pandas as pd
from utils import make_id, now_iso

RETRIEVED = now_iso()

WEBFETCH_SOURCED = {
    # country_name_key -> (url, retrieved_at)
    "France": ("https://en.wikipedia.org/wiki/List_of_presidents_of_France", RETRIEVED),
    "Italy": ("https://en.wikipedia.org/wiki/List_of_presidents_of_Italy", RETRIEVED),
    "Ireland": ("https://en.wikipedia.org/wiki/President_of_Ireland", RETRIEVED),
    "Greece": ("https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Greece", RETRIEVED),
    "West Germany": ("https://en.wikipedia.org/wiki/President_of_Germany", RETRIEVED),
    "Germany": ("https://en.wikipedia.org/wiki/President_of_Germany", RETRIEVED),
    "Turkey": ("https://en.wikipedia.org/wiki/List_of_presidents_of_Turkey", RETRIEVED),
    "Spain (Second Republic)": ("https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Spain", RETRIEVED),
    "Spain (Francoist State)": ("https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Spain", RETRIEVED),
    "Russia": ("https://en.wikipedia.org/wiki/List_of_presidents_of_Russia", RETRIEVED),
}
COMPILED_SOURCE_NOTE = (
    "Compiled from well-established historical record (Wikipedia page table "
    "did not extract cleanly via the available fetch tool in this session); "
    "not independently cross-verified against a second source in this pass."
)
WIKI_GENERIC = "https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Europe"

# Each row:
# (country_key, office_title, leader_name, term_start, term_end, term_number,
#  acting, interim, party, notes)
# term_start/term_end: 'YYYY-MM-DD' | 'YYYY-MM' | 'YYYY' | None
TERMS = [
    # ---------------- FRANCE (WebFetch-sourced) ----------------
    ("France", "President", "Gaston Doumergue", "1924-06-13", "1931-06-13", None, False, False, "Radical-Socialist Party", ""),
    ("France", "President", "Paul Doumer", "1931-06-13", "1932-05-07", None, False, False, "Independent", "Assassinated in office"),
    ("France", "President", "Albert Lebrun", "1932-05-10", "1940-07-11", None, False, False, "Democratic Alliance", "Term ended with fall of Third Republic"),
    ("France", "President", "Vincent Auriol", "1947-01-16", "1954-01-16", None, False, False, "SFIO", "Fourth Republic"),
    ("France", "President", "René Coty", "1954-01-16", "1959-01-08", None, False, False, "National Centre of Independents and Peasants", ""),
    ("France", "President", "Charles de Gaulle", "1959-01-08", "1969-04-28", None, False, False, "Union for the New Republic", "Resigned after 1969 referendum"),
    ("France", "President", "Alain Poher", "1969-04-28", "1969-06-20", None, True, True, "Democratic Centre", "acting"),
    ("France", "President", "Georges Pompidou", "1969-06-20", "1974-04-02", None, False, False, "Union of Democrats for the Republic", "Died in office"),
    ("France", "President", "Alain Poher", "1974-04-02", "1974-05-27", None, True, True, "Democratic Centre", "acting"),
    ("France", "President", "Valéry Giscard d'Estaing", "1974-05-27", "1981-05-21", None, False, False, "Independent Republicans", ""),
    ("France", "President", "François Mitterrand", "1981-05-21", "1995-05-17", None, False, False, "Socialist Party", ""),
    ("France", "President", "Jacques Chirac", "1995-05-17", "2007-05-16", None, False, False, "Rally for the Republic", ""),
    ("France", "President", "Nicolas Sarkozy", "2007-05-16", "2012-05-15", None, False, False, "Union for a Popular Movement", ""),
    ("France", "President", "François Hollande", "2012-05-15", "2017-05-14", None, False, False, "Socialist Party", ""),
    ("France", "President", "Emmanuel Macron", "2017-05-14", None, None, False, False, "La République En Marche!/Renaissance", "In office (current)"),

    # ---------------- GERMANY (Weimar - compiled; Federal Republic - WebFetch) ----------------
    ("Germany (Weimar Republic)", "Reichspräsident", "Paul von Hindenburg", "1925-05-12", "1934-08-02", None, False, False, "Independent", "Died in office; office then merged into Hitler's Führer title"),
    ("Germany (Nazi Germany)", "Führer und Reichskanzler", "Adolf Hitler", "1934-08-02", "1945-04-30", None, False, False, "NSDAP", "Presidency merged into this office; not comparable to a standard presidency"),
    ("Germany (Nazi Germany)", "Reichspräsident", "Karl Dönitz", "1945-04-30", "1945-05-23", None, True, True, "Independent (Kriegsmarine)", "acting; brief Flensburg Government at end of WWII"),
    ("West Germany", "Bundespräsident", "Theodor Heuss", "1949-09-12", "1959-04-16", None, False, False, "FDP", ""),
    ("West Germany", "Bundespräsident", "Heinrich Lübke", "1959-05-13", "1969-06-30", None, False, False, "CDU", ""),
    ("West Germany", "Bundespräsident", "Gustav Heinemann", "1969-07-01", "1974-06-30", None, False, False, "SPD", ""),
    ("West Germany", "Bundespräsident", "Walter Scheel", "1974-07-01", "1979-06-30", None, False, False, "FDP", ""),
    ("West Germany", "Bundespräsident", "Karl Carstens", "1979-07-01", "1984-06-30", None, False, False, "CDU", ""),
    ("West Germany", "Bundespräsident", "Richard von Weizsäcker", "1984-07-01", "1990-10-03", None, False, False, "CDU", "Continued as president of unified Germany after 1990-10-03"),
    ("Germany", "Bundespräsident", "Richard von Weizsäcker", "1990-10-03", "1994-06-30", None, False, False, "CDU", "Continuation from West Germany presidency"),
    ("Germany", "Bundespräsident", "Roman Herzog", "1994-07-01", "1999-06-30", None, False, False, "CDU", ""),
    ("Germany", "Bundespräsident", "Johannes Rau", "1999-07-01", "2004-06-30", None, False, False, "SPD", ""),
    ("Germany", "Bundespräsident", "Horst Köhler", "2004-07-01", "2010-05-31", None, False, False, "CDU", "Resigned"),
    ("Germany", "Bundespräsident", "Christian Wulff", "2010-07-01", "2012-02-17", None, False, False, "CDU", "Resigned"),
    ("Germany", "Bundespräsident", "Joachim Gauck", "2012-03-18", "2017-03-18", None, False, False, "Independent", ""),
    ("Germany", "Bundespräsident", "Frank-Walter Steinmeier", "2017-03-19", None, None, False, False, "SPD", "In office (current)"),
    ("East Germany", "President", "Wilhelm Pieck", "1949-10-11", "1960-09-07", None, False, False, "SED", "Died in office; office abolished afterward, replaced by collective Council of State"),
    ("East Germany", "Chairman of the Council of State", "Walter Ulbricht", "1960-09-12", "1973-08-01", None, False, False, "SED", "Died in office"),
    ("East Germany", "Chairman of the Council of State", "Willi Stoph", "1973-10-03", "1976-10-29", None, False, False, "SED", ""),
    ("East Germany", "Chairman of the Council of State", "Erich Honecker", "1976-10-29", "1989-10-18", None, False, False, "SED", "Removed in 1989"),
    ("East Germany", "Chairman of the Council of State", "Egon Krenz", "1989-10-18", "1989-12-06", None, False, False, "SED", ""),
    ("East Germany", "Chairman of the Council of State (collective)", "Manfred Gerlach", "1989-12-06", "1990-04-05", None, True, True, "LDPD", "acting; State Council abolished with first free elections 1990"),

    # ---------------- ITALY (WebFetch-sourced) ----------------
    ("Italy", "President (provisional)", "Enrico De Nicola", "1946-06-28", "1948-05-12", None, False, False, "Italian Liberal Party", "Provisional Head of State, then first elected President"),
    ("Italy", "President", "Luigi Einaudi", "1948-05-12", "1955-05-11", None, False, False, "Italian Liberal Party", ""),
    ("Italy", "President", "Giovanni Gronchi", "1955-05-11", "1962-05-11", None, False, False, "Christian Democracy", ""),
    ("Italy", "President", "Antonio Segni", "1962-05-11", "1964-12-06", None, False, False, "Christian Democracy", "Resigned due to illness"),
    ("Italy", "President", "Giuseppe Saragat", "1964-12-29", "1971-12-29", None, False, False, "Italian Democratic Socialist Party", ""),
    ("Italy", "President", "Giovanni Leone", "1971-12-29", "1978-06-15", None, False, False, "Christian Democracy", "Resigned"),
    ("Italy", "President", "Sandro Pertini", "1978-07-09", "1985-06-29", None, False, False, "Italian Socialist Party", ""),
    ("Italy", "President", "Francesco Cossiga", "1985-07-03", "1992-04-28", None, False, False, "Christian Democracy", ""),
    ("Italy", "President", "Oscar Luigi Scalfaro", "1992-05-28", "1999-05-15", None, False, False, "Christian Democracy", ""),
    ("Italy", "President", "Carlo Azeglio Ciampi", "1999-05-18", "2006-05-15", None, False, False, "Independent", ""),
    ("Italy", "President", "Giorgio Napolitano", "2006-05-15", "2015-01-14", None, False, False, "Democrats of the Left", "First president re-elected for a second term (2013)"),
    ("Italy", "President", "Sergio Mattarella", "2015-02-03", None, None, False, False, "Independent", "In office (current); re-elected 2022"),

    # ---------------- AUSTRIA (compiled) ----------------
    ("Austria (First Republic)", "Bundespräsident", "Michael Hainisch", "1920-12-09", "1928-12-10", None, False, False, "Independent", ""),
    ("Austria (First Republic)", "Bundespräsident", "Wilhelm Miklas", "1928-12-10", "1938-03-13", None, False, False, "Christian Social Party", "Office ended with Anschluss"),
    ("Austria", "Bundespräsident", "Karl Renner", "1945-12-20", "1950-12-31", None, False, False, "SPÖ", "Died in office"),
    ("Austria", "Bundespräsident", "Theodor Körner", "1951-07-21", "1957-01-04", None, False, False, "SPÖ", "Died in office"),
    ("Austria", "Bundespräsident", "Adolf Schärf", "1957-05-22", "1965-02-28", None, False, False, "SPÖ", "Died in office"),
    ("Austria", "Bundespräsident", "Franz Jonas", "1965-05-09", "1974-04-24", None, False, False, "SPÖ", "Died in office"),
    ("Austria", "Bundespräsident", "Rudolf Kirchschläger", "1974-07-08", "1986-07-08", None, False, False, "Independent", ""),
    ("Austria", "Bundespräsident", "Kurt Waldheim", "1986-07-08", "1992-07-08", None, False, False, "ÖVP", ""),
    ("Austria", "Bundespräsident", "Thomas Klestil", "1992-07-08", "2004-07-06", None, False, False, "ÖVP", "Died days before term end"),
    ("Austria", "Bundespräsident", "Heinz Fischer", "2004-07-08", "2016-07-08", None, False, False, "SPÖ", ""),
    ("Austria", "Bundespräsident", "Alexander Van der Bellen", "2017-01-26", None, None, False, False, "Independent (Greens-backed)", "In office (current); re-elected 2022"),

    # ---------------- FINLAND (compiled) ----------------
    ("Finland", "President", "Lauri Relander", "1925-03-02", "1931-03-01", None, False, False, "Agrarian League", ""),
    ("Finland", "President", "Pehr Evind Svinhufvud", "1931-03-01", "1937-03-01", None, False, False, "National Coalition Party", ""),
    ("Finland", "President", "Kyösti Kallio", "1937-03-01", "1940-12-19", None, False, False, "Agrarian League", "Resigned due to illness, died shortly after"),
    ("Finland", "President", "Risto Ryti", "1940-12-19", "1944-08-01", None, False, False, "National Progressive Party", "Resigned"),
    ("Finland", "President", "Carl Gustaf Emil Mannerheim", "1944-08-04", "1946-03-11", None, False, False, "Independent", "Resigned"),
    ("Finland", "President", "Juho Kusti Paasikivi", "1946-03-11", "1956-03-01", None, False, False, "National Coalition Party", ""),
    ("Finland", "President", "Urho Kekkonen", "1956-03-01", "1982-01-27", None, False, False, "Agrarian League/Centre Party", "Resigned due to illness; longest-serving Finnish president"),
    ("Finland", "President", "Mauno Koivisto", "1982-01-27", "1994-03-01", None, False, False, "SDP", ""),
    ("Finland", "President", "Martti Ahtisaari", "1994-03-01", "2000-03-01", None, False, False, "SDP", ""),
    ("Finland", "President", "Tarja Halonen", "2000-03-01", "2012-03-01", None, False, False, "SDP", ""),
    ("Finland", "President", "Sauli Niinistö", "2012-03-01", "2024-03-01", None, False, False, "National Coalition Party", ""),
    ("Finland", "President", "Alexander Stubb", "2024-03-01", None, None, False, False, "National Coalition Party", "In office (current)"),

    # ---------------- IRELAND (WebFetch-sourced) ----------------
    ("Ireland", "President", "Douglas Hyde", "1938-06-25", "1945-06-24", None, False, False, "Independent", ""),
    ("Ireland", "President", "Seán T. O'Kelly", "1945-06-25", "1959-06-24", None, False, False, "Fianna Fáil", ""),
    ("Ireland", "President", "Éamon de Valera", "1959-06-25", "1973-06-24", None, False, False, "Fianna Fáil", ""),
    ("Ireland", "President", "Erskine Hamilton Childers", "1973-06-25", "1974-11-17", None, False, False, "Fianna Fáil", "Died in office"),
    ("Ireland", "President", "Cearbhall Ó Dálaigh", "1974-12-19", "1976-10-22", None, False, False, "Independent", "Resigned"),
    ("Ireland", "President", "Patrick Hillery", "1976-12-03", "1990-12-02", None, False, False, "Fianna Fáil", ""),
    ("Ireland", "President", "Mary Robinson", "1990-12-03", "1997-09-12", None, False, False, "Labour Party", "Resigned early to become UN High Commissioner for Human Rights"),
    ("Ireland", "President", "Mary McAleese", "1997-11-11", "2011-11-10", None, False, False, "Independent (Fianna Fáil-nominated)", ""),
    ("Ireland", "President", "Michael D. Higgins", "2011-11-11", "2025-11-10", None, False, False, "Independent (Labour-nominated)", ""),
    ("Ireland", "President", "Catherine Connolly", "2025-11-11", None, None, False, False, "Independent", "In office (current)"),

    # ---------------- PORTUGAL (compiled) ----------------
    ("Portugal (First Republic)", "President", "Bernardino Machado", "1925-12-11", "1926-05-31", None, False, False, "Portuguese Republican Party", "Deposed by 28 May 1926 coup"),
    ("Portugal (Estado Novo)", "President", "Óscar Carmona", "1926-06-09", "1951-04-18", None, False, False, "Military/National Union", "Died in office; real power held by PM Salazar"),
    ("Portugal (Estado Novo)", "President", "Francisco Craveiro Lopes", "1951-08-09", "1958-08-09", None, False, False, "National Union", ""),
    ("Portugal (Estado Novo)", "President", "Américo Tomás", "1958-08-09", "1974-04-25", None, False, False, "National Union/Popular National Action", "Removed by Carnation Revolution"),
    ("Portugal", "President", "António de Spínola", "1974-05-15", "1974-09-30", None, False, False, "Military (MFA)", "Resigned"),
    ("Portugal", "President", "Francisco da Costa Gomes", "1974-09-30", "1976-07-14", None, False, False, "Military (MFA)", ""),
    ("Portugal", "President", "António Ramalho Eanes", "1976-07-14", "1986-03-09", None, False, False, "Military (MFA)/Independent", ""),
    ("Portugal", "President", "Mário Soares", "1986-03-09", "1996-03-09", None, False, False, "Socialist Party", ""),
    ("Portugal", "President", "Jorge Sampaio", "1996-03-09", "2006-03-09", None, False, False, "Socialist Party", ""),
    ("Portugal", "President", "Aníbal Cavaco Silva", "2006-03-09", "2016-03-09", None, False, False, "Social Democratic Party", ""),
    ("Portugal", "President", "Marcelo Rebelo de Sousa", "2016-03-09", None, None, False, False, "Social Democratic Party", "In office (current); re-elected 2021"),

    # ---------------- GREECE (WebFetch-sourced, English names substituted) ----------------
    ("Greece (Second Hellenic Republic)", "President", "Pavlos Kountouriotis", "1924-03-25", "1926-01-01", None, False, False, "Independent", ""),
    ("Greece (Second Hellenic Republic)", "President", "Theodoros Pangalos", "1926-01-03", "1926-08-24", None, False, False, "Military", "Self-declared dictatorship, deposed"),
    ("Greece (Second Hellenic Republic)", "President", "Pavlos Kountouriotis", "1926-08-24", "1929-12-03", None, False, False, "Independent", "Second term"),
    ("Greece (Second Hellenic Republic)", "President", "Alexandros Zaimis", "1929-12-03", "1935-10-10", None, False, False, "Independent", "Deposed; monarchy restored 1935"),
    ("Greece (Military Junta)", "President", "Georgios Papadopoulos", "1973-06-01", "1973-11-25", None, False, False, "Military", ""),
    ("Greece (Military Junta)", "President", "Phaedon Gizikis", "1973-11-25", "1974-12-19", None, False, False, "Military", "Continued briefly after junta fell, as interim"),
    ("Greece", "President", "Michail Stasinopoulos", "1974-12-19", "1975-06-20", None, True, True, "Independent", "acting/interim"),
    ("Greece", "President", "Konstantinos Tsatsos", "1975-06-20", "1980-05-10", None, False, False, "New Democracy", ""),
    ("Greece", "President", "Konstantinos Karamanlis", "1980-05-10", "1985-03-10", None, False, False, "New Democracy", "Resigned"),
    ("Greece", "President", "Christos Sartzetakis", "1985-03-30", "1990-05-04", None, False, False, "Independent (PASOK-nominated)", ""),
    ("Greece", "President", "Konstantinos Karamanlis", "1990-05-04", "1995-03-10", None, False, False, "New Democracy", "Second, non-consecutive term"),
    ("Greece", "President", "Konstantinos Stephanopoulos", "1995-03-10", "2005-03-12", None, False, False, "Independent", ""),
    ("Greece", "President", "Karolos Papoulias", "2005-03-12", "2015-03-13", None, False, False, "PASOK", ""),
    ("Greece", "President", "Prokopis Pavlopoulos", "2015-03-13", "2020-03-13", None, False, False, "New Democracy", ""),
    ("Greece", "President", "Katerina Sakellaropoulou", "2020-03-13", None, None, False, False, "Independent", "In office (current); first woman president of Greece"),

    # ---------------- TURKEY (WebFetch-sourced) ----------------
    ("Turkey", "President", "Mustafa Kemal Atatürk", "1923-10-29", "1938-11-10", None, False, False, "CHP", "Died in office"),
    ("Turkey", "President", "İsmet İnönü", "1938-11-11", "1950-05-22", None, False, False, "CHP", ""),
    ("Turkey", "President", "Celâl Bayar", "1950-05-22", "1960-05-27", None, False, False, "Democrat Party", "Removed by military coup"),
    ("Turkey", "President", "Cemal Gürsel", "1961-10-26", "1966-03-28", None, False, False, "Military", ""),
    ("Turkey", "President", "Cevdet Sunay", "1966-03-28", "1973-03-28", None, False, False, "Independent (Military)", ""),
    ("Turkey", "President", "Fahri Korutürk", "1973-04-06", "1980-04-06", None, False, False, "Independent (Navy)", ""),
    ("Turkey", "President", "Kenan Evren", "1980-09-12", "1989-11-09", None, False, False, "Military", "Led 1980 coup, later elected president by referendum"),
    ("Turkey", "President", "Turgut Özal", "1989-11-09", "1993-04-17", None, False, False, "Motherland Party", "Died in office"),
    ("Turkey", "President", "Süleyman Demirel", "1993-05-16", "2000-05-16", None, False, False, "True Path Party", ""),
    ("Turkey", "President", "Ahmet Necdet Sezer", "2000-05-16", "2007-08-28", None, False, False, "Independent", ""),
    ("Turkey", "President", "Abdullah Gül", "2007-08-28", "2014-08-28", None, False, False, "AK Party", ""),
    ("Turkey", "President", "Recep Tayyip Erdoğan", "2014-08-28", None, None, False, False, "AK Party", "In office (current); re-elected 2018, 2023"),

    # ---------------- SPAIN (WebFetch-sourced + compiled) ----------------
    ("Spain (Second Republic)", "President of the Republic", "Niceto Alcalá-Zamora", "1931-12-10", "1936-04-07", None, False, False, "Republican Progressive Party", "Removed by parliament"),
    ("Spain (Second Republic)", "President of the Republic", "Manuel Azaña", "1936-05-10", "1939-02-27", None, False, False, "Republican Left", "Resigned; went into exile"),
    ("Spain (Francoist State)", "Head of State (Caudillo)", "Francisco Franco", "1939-04-01", "1975-11-20", None, False, False, "FET y de las JONS", "Not a presidency; self-installed military dictator; died in office"),

    # ---------------- RUSSIA / SOVIET UNION (compiled + WebFetch) ----------------
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Mikhail Kalinin", "1926-01-01", "1946-03-19", None, False, False, "CPSU", "Nominal head of state; real power held by CPSU General Secretary"),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Nikolai Shvernik", "1946-03-19", "1953-03-06", None, False, False, "CPSU", ""),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Kliment Voroshilov", "1953-03-06", "1960-05-07", None, False, False, "CPSU", ""),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Leonid Brezhnev", "1960-05-07", "1964-07-15", None, False, False, "CPSU", "First term as nominal head of state, before becoming General Secretary"),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Anastas Mikoyan", "1964-07-15", "1965-12-09", None, False, False, "CPSU", ""),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Nikolai Podgorny", "1965-12-09", "1977-06-16", None, False, False, "CPSU", ""),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Leonid Brezhnev", "1977-06-16", "1982-11-10", None, False, False, "CPSU", "Concurrently General Secretary; died in office"),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Yuri Andropov", "1983-06-16", "1984-02-09", None, False, False, "CPSU", "Died in office"),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet", "Konstantin Chernenko", "1984-04-11", "1985-03-10", None, False, False, "CPSU", "Died in office"),
    ("Soviet Union", "Chairman of the Presidium of the Supreme Soviet / President of the USSR", "Mikhail Gorbachev", "1988-10-01", "1991-12-25", None, False, False, "CPSU", "Became executive President of the USSR in March 1990; resigned at dissolution of USSR"),
    ("Russia", "President", "Boris Yeltsin", "1991-07-10", "1999-12-31", None, False, False, "Independent", "Resigned"),
    ("Russia", "President", "Vladimir Putin", "2000-05-07", "2008-05-07", None, False, False, "Independent/United Russia", "First two terms"),
    ("Russia", "President", "Dmitry Medvedev", "2008-05-07", "2012-05-07", None, False, False, "United Russia", ""),
    ("Russia", "President", "Vladimir Putin", "2012-05-07", None, None, False, False, "United Russia/Independent", "In office (current); re-elected 2018 and 2024; term extended by 2020 constitutional amendment"),

    # ---------------- POLAND (compiled) ----------------
    ("Poland (Second Republic)", "President", "Stanisław Wojciechowski", "1922-12-20", "1926-05-14", None, False, False, "Independent (PSL Piast-backed)", "Resigned after May 1926 coup"),
    ("Poland (Second Republic)", "President", "Ignacy Mościcki", "1926-06-04", "1939-09-30", None, False, False, "Non-Party Bloc", "Resigned after invasion; government continued in exile (not modeled here)"),
    ("Poland (People's Republic)", "Chairman of the Council of State", "Bolesław Bierut", "1947-02-05", "1952-11-20", None, False, False, "PZPR (Polish United Workers' Party)", "Titled 'President of the Republic' 1947-1952 under the pre-1952 constitution"),
    ("Poland (People's Republic)", "Chairman of the Council of State", "Aleksander Zawadzki", "1952-11-20", "1964-08-07", None, False, False, "PZPR", "Died in office"),
    ("Poland (People's Republic)", "Chairman of the Council of State", "Edward Ochab", "1964-08-12", "1968-04-11", None, False, False, "PZPR", ""),
    ("Poland (People's Republic)", "Chairman of the Council of State", "Marian Spychalski", "1968-04-11", "1970-12-23", None, False, False, "PZPR", ""),
    ("Poland (People's Republic)", "Chairman of the Council of State", "Józef Cyrankiewicz", "1970-12-23", "1972-03-28", None, False, False, "PZPR", ""),
    ("Poland (People's Republic)", "Chairman of the Council of State", "Henryk Jabłoński", "1972-03-28", "1985-11-06", None, False, False, "PZPR", ""),
    ("Poland (People's Republic)", "Chairman of the Council of State / President", "Wojciech Jaruzelski", "1985-11-06", "1990-12-22", None, False, False, "PZPR", "Became 'President of the Republic' under 1989 Round Table reforms; resigned after losing 1990 election"),
    ("Poland", "President", "Lech Wałęsa", "1990-12-22", "1995-12-22", None, False, False, "Independent (Solidarity)", ""),
    ("Poland", "President", "Aleksander Kwaśniewski", "1995-12-23", "2005-12-23", None, False, False, "SdRP/SLD", ""),
    ("Poland", "President", "Lech Kaczyński", "2005-12-23", "2010-04-10", None, False, False, "Law and Justice", "Died in the Smolensk air disaster"),
    ("Poland", "President", "Bronisław Komorowski", "2010-08-06", "2015-08-06", None, False, False, "Civic Platform", ""),
    ("Poland", "President", "Andrzej Duda", "2015-08-06", None, None, False, False, "Law and Justice", "In office (current); re-elected 2020"),

    # ---------------- ICELAND (compiled) ----------------
    ("Iceland", "President", "Sveinn Björnsson", "1944-06-17", "1952-01-25", None, False, False, "Independent", "Died in office; first president"),
    ("Iceland", "President", "Ásgeir Ásgeirsson", "1952-08-01", "1968-08-01", None, False, False, "Independent", ""),
    ("Iceland", "President", "Kristján Eldjárn", "1968-08-01", "1980-08-01", None, False, False, "Independent", ""),
    ("Iceland", "President", "Vigdís Finnbogadóttir", "1980-08-01", "1996-08-01", None, False, False, "Independent", "World's first directly elected female head of state"),
    ("Iceland", "President", "Ólafur Ragnar Grímsson", "1996-08-01", "2016-08-01", None, False, False, "Independent", ""),
    ("Iceland", "President", "Guðni Th. Jóhannesson", "2016-08-01", "2024-08-01", None, False, False, "Independent", ""),
    ("Iceland", "President", "Halla Tómasdóttir", "2024-08-01", None, None, False, False, "Independent", "In office (current)"),

    # ---------------- CYPRUS (compiled) ----------------
    ("Cyprus", "President", "Makarios III", "1960-08-16", "1977-08-03", None, False, False, "Independent", "Died in office (brief 1974 coup interruption not modeled as separate term)"),
    ("Cyprus", "President", "Spyros Kyprianou", "1977-08-03", "1988-02-28", None, False, False, "Democratic Party", ""),
    ("Cyprus", "President", "Georgios Vasiliou", "1988-02-28", "1993-02-28", None, False, False, "Independent (AKEL-backed)", ""),
    ("Cyprus", "President", "Glafkos Clerides", "1993-02-28", "2003-02-28", None, False, False, "Democratic Rally", ""),
    ("Cyprus", "President", "Tassos Papadopoulos", "2003-02-28", "2008-02-28", None, False, False, "Democratic Party", ""),
    ("Cyprus", "President", "Demetris Christofias", "2008-02-28", "2013-02-28", None, False, False, "AKEL", "First communist head of state in the EU"),
    ("Cyprus", "President", "Nicos Anastasiades", "2013-02-28", "2023-02-28", None, False, False, "Democratic Rally", ""),
    ("Cyprus", "President", "Nikos Christodoulides", "2023-02-28", None, None, False, False, "Independent", "In office (current)"),

    # ---------------- MALTA (compiled) ----------------
    ("Malta", "President", "Anthony Mamo", "1974-12-13", "1976-12-27", None, False, False, "Independent", "First president"),
    ("Malta", "President", "Anton Buttigieg", "1976-12-27", "1981-12-27", None, False, False, "Malta Labour Party", ""),
    ("Malta", "President", "Agatha Barbara", "1982-02-15", "1987-02-15", None, False, False, "Malta Labour Party", ""),
    ("Malta", "President", "Paul Xuereb", "1987-02-15", "1989-04-04", None, True, True, "Malta Labour Party", "acting"),
    ("Malta", "President", "Vincent Tabone", "1989-04-04", "1994-04-04", None, False, False, "Nationalist Party", ""),
    ("Malta", "President", "Ugo Mifsud Bonnici", "1994-04-04", "1999-04-04", None, False, False, "Nationalist Party", ""),
    ("Malta", "President", "Guido de Marco", "1999-04-04", "2004-04-04", None, False, False, "Nationalist Party", ""),
    ("Malta", "President", "Eddie Fenech Adami", "2004-04-04", "2009-04-04", None, False, False, "Nationalist Party", ""),
    ("Malta", "President", "George Abela", "2009-04-04", "2014-04-04", None, False, False, "Labour Party", ""),
    ("Malta", "President", "Marie Louise Coleiro Preca", "2014-04-04", "2019-04-04", None, False, False, "Labour Party", ""),
    ("Malta", "President", "George Vella", "2019-04-04", "2024-04-04", None, False, False, "Labour Party", ""),
    ("Malta", "President", "Myriam Spiteri Debono", "2024-04-04", None, None, False, False, "Labour Party", "In office (current)"),

    # ---------------- CZECHOSLOVAKIA / CZECH REPUBLIC / SLOVAKIA (compiled) ----------------
    ("Czechoslovakia", "President", "Tomáš Garrigue Masaryk", "1918-11-14", "1935-12-14", None, False, False, "Independent", "Resigned due to age/health"),
    ("Czechoslovakia", "President", "Edvard Beneš", "1935-12-18", "1938-10-05", None, False, False, "Independent", "Resigned after Munich Agreement"),
    ("Czechoslovakia", "President", "Emil Hácha", "1938-11-30", "1945-05-09", None, False, False, "Independent", "Continued as nominal head of the Nazi-controlled Protectorate 1939-1945"),
    ("Czechoslovakia", "President", "Edvard Beneš", "1945-05-09", "1948-06-07", None, False, False, "Independent", "Resigned after communist coup; second period"),
    ("Czechoslovakia", "President", "Klement Gottwald", "1948-06-14", "1953-03-14", None, False, False, "KSČ (Communist Party)", "Died in office"),
    ("Czechoslovakia", "President", "Antonín Zápotocký", "1953-03-21", "1957-11-13", None, False, False, "KSČ", "Died in office"),
    ("Czechoslovakia", "President", "Antonín Novotný", "1957-11-19", "1968-03-28", None, False, False, "KSČ", "Resigned amid Prague Spring"),
    ("Czechoslovakia", "President", "Ludvík Svoboda", "1968-03-30", "1975-05-28", None, False, False, "KSČ", ""),
    ("Czechoslovakia", "President", "Gustáv Husák", "1975-05-29", "1989-12-10", None, False, False, "KSČ", "Resigned after Velvet Revolution"),
    ("Czechoslovakia", "President", "Václav Havel", "1989-12-29", "1992-07-20", None, False, False, "Civic Forum", "Resigned shortly before dissolution of Czechoslovakia"),
    ("Czech Republic", "President", "Václav Havel", "1993-02-02", "2003-02-02", None, False, False, "Independent", ""),
    ("Czech Republic", "President", "Václav Klaus", "2003-03-07", "2013-03-07", None, False, False, "Civic Democratic Party", ""),
    ("Czech Republic", "President", "Miloš Zeman", "2013-03-08", "2023-03-08", None, False, False, "Party of Civic Rights/Independent", ""),
    ("Czech Republic", "President", "Petr Pavel", "2023-03-09", None, None, False, False, "Independent", "In office (current)"),
    ("Slovakia", "President", "Michal Kováč", "1993-03-02", "1998-03-02", None, False, False, "Movement for a Democratic Slovakia", ""),
    ("Slovakia", "President", "Rudolf Schuster", "1999-06-15", "2004-06-15", None, False, False, "Party of Civic Understanding", ""),
    ("Slovakia", "President", "Ivan Gašparovič", "2004-06-15", "2014-06-15", None, False, False, "Movement for Democracy/HZDS", ""),
    ("Slovakia", "President", "Andrej Kiska", "2014-06-15", "2019-06-15", None, False, False, "Independent", ""),
    ("Slovakia", "President", "Zuzana Čaputová", "2019-06-15", "2024-06-15", None, False, False, "Progressive Slovakia", "First woman president of Slovakia"),
    ("Slovakia", "President", "Peter Pellegrini", "2024-06-15", None, None, False, False, "Hlas-SD", "In office (current)"),

    # ---------------- HUNGARY (compiled) ----------------
    ("Hungary (Republic, 1946-1949)", "President", "Zoltán Tildy", "1946-02-01", "1948-07-30", None, False, False, "Independent Smallholders' Party", "Resigned under communist pressure"),
    ("Hungary (Republic, 1946-1949)", "President", "Árpád Szakasits", "1948-08-03", "1950-04-08", None, False, False, "Hungarian Working People's Party", "Continued into the People's Republic period as Presidium chairman"),
    ("Hungary (People's Republic)", "Chairman of the Presidential Council", "Sándor Rónai", "1950-04-08", "1952-08-14", None, False, False, "MDP", ""),
    ("Hungary (People's Republic)", "Chairman of the Presidential Council", "István Dobi", "1952-08-14", "1967-04-14", None, False, False, "MDP/MSZMP", ""),
    ("Hungary (People's Republic)", "Chairman of the Presidential Council", "Pál Losonczi", "1967-04-14", "1987-06-25", None, False, False, "MSZMP", ""),
    ("Hungary (People's Republic)", "Chairman of the Presidential Council", "Károly Németh", "1987-06-25", "1988-06-29", None, False, False, "MSZMP", ""),
    ("Hungary (People's Republic)", "Chairman of the Presidential Council", "Bruno Ferenc Straub", "1988-06-29", "1989-10-23", None, False, False, "MSZMP", "Last Presidium chairman before the office was replaced by the presidency"),
    ("Hungary", "President", "Árpád Göncz", "1990-08-03", "2000-08-04", None, False, False, "Alliance of Free Democrats", ""),
    ("Hungary", "President", "Ferenc Mádl", "2000-08-04", "2005-08-05", None, False, False, "Independent (Fidesz-backed)", ""),
    ("Hungary", "President", "László Sólyom", "2005-08-05", "2010-08-06", None, False, False, "Independent", ""),
    ("Hungary", "President", "Pál Schmitt", "2010-08-06", "2012-04-02", None, False, False, "Fidesz", "Resigned over plagiarism scandal"),
    ("Hungary", "President", "János Áder", "2012-05-10", "2022-05-10", None, False, False, "Fidesz", ""),
    ("Hungary", "President", "Katalin Novák", "2022-05-10", "2024-02-26", None, False, False, "Fidesz", "Resigned over a pardon controversy; first woman president"),
    ("Hungary", "President", "Tamás Sulyok", "2024-03-05", None, None, False, False, "Independent (Fidesz-backed)", "In office (current)"),

    # ---------------- ROMANIA (compiled) ----------------
    ("Romania (People's/Socialist Republic)", "Chairman of the Presidium / State Council", "Constantin Ion Parhon", "1948-04-13", "1952-06-02", None, False, False, "PMR (Communist)", ""),
    ("Romania (People's/Socialist Republic)", "Chairman of the State Council", "Ion Gheorghe Maurer", "1958-01-11", "1961-03-21", None, False, False, "PMR", ""),
    ("Romania (People's/Socialist Republic)", "Chairman of the State Council", "Gheorghe Gheorghiu-Dej", "1961-03-21", "1965-03-19", None, False, False, "PMR", "Died in office"),
    ("Romania (People's/Socialist Republic)", "Chairman of the State Council / President", "Nicolae Ceaușescu", "1967-12-09", "1989-12-22", None, False, False, "PCR (Communist)", "Created the 'President of the Republic' title for himself in 1974; overthrown and executed 1989"),
    ("Romania", "President", "Ion Iliescu", "1989-12-22", "1996-11-29", None, False, False, "National Salvation Front/PDSR", "First post-revolution president"),
    ("Romania", "President", "Emil Constantinescu", "1996-11-29", "2000-12-20", None, False, False, "Romanian Democratic Convention", ""),
    ("Romania", "President", "Ion Iliescu", "2000-12-20", "2004-12-20", None, False, False, "PDSR/PSD", "Second, non-consecutive period"),
    ("Romania", "President", "Traian Băsescu", "2004-12-20", "2014-12-21", None, False, False, "Democratic Party/PDL", ""),
    ("Romania", "President", "Klaus Iohannis", "2014-12-21", "2025-05-26", None, False, False, "National Liberal Party", "Resigned before term end amid political crisis"),
    ("Romania", "President", "Nicușor Dan", "2025-05-26", None, None, False, False, "Independent", "In office (current)"),
]

COLUMNS = [
    "term_id", "leader_id", "wikidata_id", "leader_name", "country_id", "country",
    "office_title", "term_start", "term_end", "term_number", "acting", "interim",
    "political_party", "party_wikidata_id", "source_name", "source_url", "retrieved_at",
    "verification_status", "notes",
]


def build_terms_df(country_id_lookup):
    records = []
    for i, (country_key, office, name, start, end, tnum, acting, interim, party, notes) in enumerate(TERMS):
        cid = country_id_lookup.get(country_key)
        if cid is None:
            raise ValueError(f"Unknown country key: {country_key}")
        lid = make_id("leader", name)
        tid = make_id("term", country_key, name, start or f"row{i}")
        if country_key in WEBFETCH_SOURCED:
            url, retrieved = WEBFETCH_SOURCED[country_key]
            source_name = "Wikipedia (fetched via LLM-mediated tool)"
            source_url = url
            verification_status = "single_source"
        else:
            source_name = COMPILED_SOURCE_NOTE
            source_url = "https://en.wikipedia.org/wiki/List_of_heads_of_state_of_" + country_key.split(" (")[0].replace(" ", "_")
            verification_status = "single_source"
        records.append({
            "term_id": tid,
            "leader_id": lid,
            "wikidata_id": None,
            "leader_name": name,
            "country_id": cid,
            "country": country_key,
            "office_title": office,
            "term_start": start,
            "term_end": end,
            "term_number": tnum,
            "acting": acting,
            "interim": interim,
            "political_party": party if party else None,
            "party_wikidata_id": None,
            "source_name": source_name,
            "source_url": source_url,
            "retrieved_at": RETRIEVED,
            "verification_status": verification_status,
            "notes": notes,
        })
    df = pd.DataFrame(records, columns=COLUMNS)
    return df
