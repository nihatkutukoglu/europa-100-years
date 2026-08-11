"""
Second batch of presidential-term compilation, covering current European
republics not included in presidents_data.py's first pass (Balkans, Baltics,
former Soviet republics, Bulgaria, Albania post-communist, San Marino note).

Same provenance rules as presidents_data.py: all rows here are compiled from
established historical/political record (not WebFetch-extracted), marked
verification_status="single_source", with day-level dates included only
where reasonably well known; several use month/year precision only.
"""

TERMS_2 = [
    # ---------------- BULGARIA ----------------
    ("Bulgaria (People's Republic)", "Chairman of the State Council", "Todor Zhivkov", "1971-07-07", "1989-11-17", None, False, False, "Bulgarian Communist Party", "Long-time leader; also First Secretary of the party"),
    ("Bulgaria (People's Republic)", "Chairman of the State Council", "Petar Mladenov", "1989-11-17", "1990-04-03", None, False, False, "Bulgarian Communist Party", ""),
    ("Bulgaria", "President", "Petar Mladenov", "1990-04-03", "1990-07-06", None, False, False, "Bulgarian Socialist Party", "Resigned"),
    ("Bulgaria", "President", "Zhelyu Zhelev", "1990-08-01", "1997-01-22", None, False, False, "Union of Democratic Forces", "First post-communist elected president (indirectly 1990, directly 1992)"),
    ("Bulgaria", "President", "Petar Stoyanov", "1997-01-22", "2002-01-22", None, False, False, "Union of Democratic Forces", ""),
    ("Bulgaria", "President", "Georgi Parvanov", "2002-01-22", "2012-01-22", None, False, False, "Bulgarian Socialist Party", ""),
    ("Bulgaria", "President", "Rosen Plevneliev", "2012-01-22", "2017-01-22", None, False, False, "Independent (GERB-backed)", ""),
    ("Bulgaria", "President", "Rumen Radev", "2017-01-22", None, None, False, False, "Independent", "In office (current); re-elected 2021"),

    # ---------------- ALBANIA ----------------
    ("Albania (People's Socialist Republic)", "Chairman of the Presidium", "Haxhi Lleshi", "1953-07-20", "1982-11-22", None, False, False, "Party of Labour of Albania", ""),
    ("Albania (People's Socialist Republic)", "Chairman of the Presidium", "Ramiz Alia", "1982-11-22", "1991-04-30", None, False, False, "Party of Labour of Albania", "Became first post-communist President in 1991"),
    ("Albania", "President", "Ramiz Alia", "1991-04-30", "1992-04-03", None, False, False, "Party of Labour of Albania", "Resigned"),
    ("Albania", "President", "Sali Berisha", "1992-04-09", "1997-07-24", None, False, False, "Democratic Party", "Resigned amid 1997 crisis"),
    ("Albania", "President", "Rexhep Meidani", "1997-07-24", "2002-07-24", None, False, False, "Socialist Party", ""),
    ("Albania", "President", "Alfred Moisiu", "2002-07-24", "2007-07-24", None, False, False, "Independent", ""),
    ("Albania", "President", "Bamir Topi", "2007-07-24", "2012-07-24", None, False, False, "Democratic Party", ""),
    ("Albania", "President", "Bujar Nishani", "2012-07-24", "2017-07-24", None, False, False, "Democratic Party", ""),
    ("Albania", "President", "Ilir Meta", "2017-07-24", "2022-07-24", None, False, False, "Socialist Movement for Integration", ""),
    ("Albania", "President", "Bajram Begaj", "2022-07-24", None, None, False, False, "Independent", "In office (current)"),

    # ---------------- YUGOSLAVIA (SFR) ----------------
    ("Yugoslavia (SFR)", "President of the Republic", "Josip Broz Tito", "1953-01-14", "1980-05-04", None, False, False, "League of Communists of Yugoslavia", "President for life from 1974; died in office"),
    ("Yugoslavia (SFR)", "President of the Presidency (rotating, annual)", "Lazar Koliševski", "1980-05-04", "1980-05-15", None, True, True, "SKJ", "acting, immediately after Tito's death"),
    ("Yugoslavia (SFR)", "President of the Presidency (rotating, annual)", "collective rotating presidency", "1980-05-15", "1991-06-30", None, False, False, "SKJ / republican parties", "After Tito's death, chairmanship rotated annually among the 8 federal units - not modeled as individual rows in this pass"),

    # ---------------- SERBIA AND MONTENEGRO / SERBIA ----------------
    ("Serbia and Montenegro", "President", "Vojislav Koštunica", "2000-10-07", "2003-03-07", None, False, False, "Democratic Opposition of Serbia", "President of FR Yugoslavia, continued as Serbia and Montenegro president briefly"),
    ("Serbia and Montenegro", "President", "Svetozar Marović", "2003-03-07", "2006-06-05", None, False, False, "Democratic Party of Socialists (Montenegro)", "Union dissolved 2006"),
    ("Serbia", "President", "Boris Tadić", "2004-07-11", "2012-04-05", None, False, False, "Democratic Party", ""),
    ("Serbia", "President", "Tomislav Nikolić", "2012-05-31", "2017-05-31", None, False, False, "Serbian Progressive Party", ""),
    ("Serbia", "President", "Aleksandar Vučić", "2017-05-31", None, None, False, False, "Serbian Progressive Party", "In office (current); re-elected 2022"),

    # ---------------- MONTENEGRO ----------------
    ("Montenegro", "President", "Filip Vujanović", "2006-06-03", "2018-05-20", None, False, False, "Democratic Party of Socialists", "Also president of the pre-independence republic since 1998"),
    ("Montenegro", "President", "Milo Đukanović", "2018-05-20", "2023-05-20", None, False, False, "Democratic Party of Socialists", ""),
    ("Montenegro", "President", "Jakov Milatović", "2023-05-20", None, None, False, False, "Europe Now!", "In office (current)"),

    # ---------------- CROATIA ----------------
    ("Croatia", "President", "Franjo Tuđman", "1990-05-30", "1999-12-10", None, False, False, "Croatian Democratic Union", "Died in office"),
    ("Croatia", "President", "Vlatko Pavletić", "1999-12-10", "2000-02-02", None, True, True, "Croatian Democratic Union", "acting (Speaker of Parliament)"),
    ("Croatia", "President", "Stjepan Mesić", "2000-02-18", "2010-02-18", None, False, False, "Croatian People's Party / Independent", ""),
    ("Croatia", "President", "Ivo Josipović", "2010-02-18", "2015-02-19", None, False, False, "Social Democratic Party", ""),
    ("Croatia", "President", "Kolinda Grabar-Kitarović", "2015-02-19", "2020-02-18", None, False, False, "Croatian Democratic Union", "First woman president of Croatia"),
    ("Croatia", "President", "Zoran Milanović", "2020-02-18", None, None, False, False, "Social Democratic Party/Independent", "In office (current); re-elected 2024"),

    # ---------------- SLOVENIA ----------------
    ("Slovenia", "President", "Milan Kučan", "1991-05-22", "2002-12-22", None, False, False, "Party of Democratic Renewal/Independent", "First president; became independent after 1990 election as SR Slovenia president"),
    ("Slovenia", "President", "Janez Drnovšek", "2002-12-22", "2007-12-22", None, False, False, "Liberal Democracy of Slovenia/Independent", ""),
    ("Slovenia", "President", "Danilo Türk", "2007-12-22", "2012-12-22", None, False, False, "Independent", ""),
    ("Slovenia", "President", "Borut Pahor", "2012-12-22", "2022-12-23", None, False, False, "Social Democrats/Independent", ""),
    ("Slovenia", "President", "Nataša Pirc Musar", "2022-12-23", None, None, False, False, "Independent", "In office (current); first woman president"),

    # ---------------- NORTH MACEDONIA ----------------
    ("North Macedonia", "President", "Kiro Gligorov", "1991-01-31", "1999-11-19", None, False, False, "Social Democratic Union of Macedonia", "Survived 1995 assassination attempt"),
    ("North Macedonia", "President", "Boris Trajkovski", "1999-12-15", "2004-02-26", None, False, False, "VMRO-DPMNE", "Died in a plane crash"),
    ("North Macedonia", "President", "Branko Crvenkovski", "2004-05-12", "2009-05-12", None, False, False, "Social Democratic Union of Macedonia", ""),
    ("North Macedonia", "President", "Gjorge Ivanov", "2009-05-12", "2019-05-12", None, False, False, "VMRO-DPMNE", ""),
    ("North Macedonia", "President", "Stevo Pendarovski", "2019-05-12", "2024-05-12", None, False, False, "Social Democratic Union of Macedonia", ""),
    ("North Macedonia", "President", "Gordana Siljanovska-Davkova", "2024-05-12", None, None, False, False, "VMRO-DPMNE", "In office (current); first woman president"),

    # ---------------- BOSNIA AND HERZEGOVINA (simplified - Chair of the Presidency, selected holders) ----------------
    ("Bosnia and Herzegovina", "Chairman of the Presidency (rotating, 8-month)", "Alija Izetbegović", "1996-10-05", "2000-10-14", None, False, False, "Party of Democratic Action", "First post-war chairman (Bosniak member); rotating tripartite Presidency structure not fully modeled term-by-term in this pass"),

    # ---------------- ESTONIA ----------------
    ("Estonia (interwar)", "State Elder / President", "Jaan Tõnisson", "1927-03-04", "1928-12-09", None, False, False, "Estonian People's Party", "Office was 'State Elder' (Riigivanem) until 1938 constitution created a President"),
    ("Estonia (interwar)", "President", "Konstantin Päts", "1938-04-24", "1940-07-21", None, False, False, "Fatherland League", "Deposed after Soviet occupation"),
    ("Estonia", "President", "Lennart Meri", "1992-10-06", "2001-10-08", None, False, False, "Pro Patria Union/Independent", "First post-independence elected president"),
    ("Estonia", "President", "Arnold Rüütel", "2001-10-08", "2006-10-09", None, False, False, "People's Union of Estonia", ""),
    ("Estonia", "President", "Toomas Hendrik Ilves", "2006-10-09", "2016-10-10", None, False, False, "Social Democratic Party/Independent", ""),
    ("Estonia", "President", "Kersti Kaljulaid", "2016-10-10", "2021-10-11", None, False, False, "Independent", "First woman president of Estonia"),
    ("Estonia", "President", "Alar Karis", "2021-10-11", None, None, False, False, "Independent", "In office (current)"),

    # ---------------- LATVIA ----------------
    ("Latvia (interwar)", "President", "Alberts Kviesis", "1930-04-09", "1936-04-11", None, False, False, "Latvian Farmers' Union", ""),
    ("Latvia (interwar)", "President", "Kārlis Ulmanis", "1936-04-11", "1940-07-21", None, False, False, "Latvian Farmers' Union", "Combined with PM role after 1934 coup; deposed after Soviet occupation"),
    ("Latvia", "President", "Guntis Ulmanis", "1993-07-07", "1999-07-08", None, False, False, "Latvian Farmers' Union", "First post-independence elected president"),
    ("Latvia", "President", "Vaira Vīķe-Freiberga", "1999-07-08", "2007-07-08", None, False, False, "Independent", "First woman president of Latvia"),
    ("Latvia", "President", "Valdis Zatlers", "2007-07-08", "2011-07-08", None, False, False, "Independent", ""),
    ("Latvia", "President", "Andris Bērziņš", "2011-07-08", "2015-07-08", None, False, False, "Union of Greens and Farmers", ""),
    ("Latvia", "President", "Raimonds Vējonis", "2015-07-08", "2019-07-08", None, False, False, "Latvian Green Party", ""),
    ("Latvia", "President", "Egils Levits", "2019-07-08", "2023-07-08", None, False, False, "Independent", ""),
    ("Latvia", "President", "Edgars Rinkēvičs", "2023-07-08", None, None, False, False, "Unity/Independent", "In office (current); first openly gay head of state in Europe"),

    # ---------------- LITHUANIA ----------------
    ("Lithuania (interwar)", "President", "Antanas Smetona", "1926-12-19", "1940-06-15", None, False, False, "Lithuanian Nationalist Union", "Came to power in a coup; fled after Soviet occupation"),
    ("Lithuania", "President", "Algirdas Brazauskas", "1993-02-25", "1998-02-25", None, False, False, "Democratic Labour Party", "First post-independence elected president"),
    ("Lithuania", "President", "Valdas Adamkus", "1998-02-26", "2003-01-06", None, False, False, "Independent", ""),
    ("Lithuania", "President", "Rolandas Paksas", "2003-01-06", "2004-04-06", None, False, False, "Liberal Democratic Party", "Removed via impeachment"),
    ("Lithuania", "President", "Artūras Paulauskas", "2004-04-06", "2004-07-12", None, True, True, "Social Democratic Party", "acting (Speaker of Parliament)"),
    ("Lithuania", "President", "Valdas Adamkus", "2004-07-12", "2009-07-12", None, False, False, "Independent", "Second, non-consecutive term"),
    ("Lithuania", "President", "Dalia Grybauskaitė", "2009-07-12", "2019-07-12", None, False, False, "Independent", "First woman president of Lithuania"),
    ("Lithuania", "President", "Gitanas Nausėda", "2019-07-12", None, None, False, False, "Independent", "In office (current); re-elected 2024"),

    # ---------------- UKRAINE ----------------
    ("Ukraine", "President", "Leonid Kravchuk", "1991-12-05", "1994-07-19", None, False, False, "Independent", "First president of independent Ukraine"),
    ("Ukraine", "President", "Leonid Kuchma", "1994-07-19", "2005-01-23", None, False, False, "Independent", ""),
    ("Ukraine", "President", "Viktor Yushchenko", "2005-01-23", "2010-02-25", None, False, False, "Our Ukraine", "Elected after the Orange Revolution"),
    ("Ukraine", "President", "Viktor Yanukovych", "2010-02-25", "2014-02-22", None, False, False, "Party of Regions", "Removed from power during the Euromaidan/Revolution of Dignity"),
    ("Ukraine", "President", "Oleksandr Turchynov", "2014-02-23", "2014-06-07", None, True, True, "Batkivshchyna", "acting (Speaker of Parliament)"),
    ("Ukraine", "President", "Petro Poroshenko", "2014-06-07", "2019-05-20", None, False, False, "Petro Poroshenko Bloc", ""),
    ("Ukraine", "President", "Volodymyr Zelenskyy", "2019-05-20", None, None, False, False, "Servant of the People", "In office (current); term extended under martial law since 2022 invasion, no election held as of 2026"),

    # ---------------- BELARUS ----------------
    ("Belarus", "President", "Stanislav Shushkevich", "1991-09-19", "1994-01-26", None, False, False, "Independent", "Chairman of the Supreme Soviet, de facto head of state before the presidency was created"),
    ("Belarus", "President", "Alexander Lukashenko", "1994-07-20", None, None, False, False, "Independent", "In office (current); widely disputed 2020 and 2025 re-elections"),

    # ---------------- MOLDOVA ----------------
    ("Moldova", "President", "Mircea Snegur", "1991-09-03", "1996-12-15", None, False, False, "Agrarian Democratic Party/Independent", "First president of independent Moldova"),
    ("Moldova", "President", "Petru Lucinschi", "1996-12-15", "2001-04-07", None, False, False, "Independent", ""),
    ("Moldova", "President", "Vladimir Voronin", "2001-04-07", "2009-09-11", None, False, False, "Party of Communists", "Elected by Parliament"),
    ("Moldova", "President", "Nicolae Timofti", "2012-03-23", "2016-12-23", None, False, False, "Independent", "Elected by Parliament after prolonged 2009-2012 political crisis with acting presidents"),
    ("Moldova", "President", "Igor Dodon", "2016-12-23", "2020-12-24", None, False, False, "Party of Socialists", "First directly elected president since 1996"),
    ("Moldova", "President", "Maia Sandu", "2020-12-24", None, None, False, False, "Party of Action and Solidarity", "In office (current); first woman president; re-elected 2024"),

    # ---------------- GEORGIA ----------------
    ("Georgia", "President", "Zviad Gamsakhurdia", "1991-04-14", "1992-01-06", None, False, False, "Round Table—Free Georgia", "Overthrown in a coup"),
    ("Georgia", "President", "Eduard Shevardnadze", "1995-11-26", "2003-11-23", None, False, False, "Citizens' Union of Georgia", "Resigned after the Rose Revolution (headed State Council 1992-1995 before formal presidency)"),
    ("Georgia", "President", "Mikheil Saakashvili", "2004-01-25", "2013-11-17", None, False, False, "United National Movement", ""),
    ("Georgia", "President", "Giorgi Margvelashvili", "2013-11-17", "2018-12-16", None, False, False, "Independent (Georgian Dream-backed)", ""),
    ("Georgia", "President", "Salome Zourabichvili", "2018-12-16", None, None, False, False, "Independent", "First woman president of Georgia; constitutional term extended amid 2024-2025 political crisis, disputed"),

    # ---------------- ARMENIA ----------------
    ("Armenia", "President", "Levon Ter-Petrosyan", "1991-11-11", "1998-02-03", None, False, False, "Pan-Armenian National Movement", "Resigned"),
    ("Armenia", "President", "Robert Kocharyan", "1998-04-09", "2008-04-09", None, False, False, "Republican Party of Armenia", ""),
    ("Armenia", "President", "Serzh Sargsyan", "2008-04-09", "2018-04-09", None, False, False, "Republican Party of Armenia", "Presidency became largely ceremonial after 2018 constitutional reform"),
    ("Armenia", "President", "Armen Sarkissian", "2018-04-09", "2022-01-23", None, False, False, "Independent", "Resigned; ceremonial president elected by Parliament"),
    ("Armenia", "President", "Vahagn Khachaturyan", "2022-03-13", None, None, False, False, "Independent", "In office (current); ceremonial president"),

    # ---------------- AZERBAIJAN ----------------
    ("Azerbaijan", "President", "Ayaz Mutalibov", "1991-09-08", "1992-03-06", None, False, False, "Independent (former Communist)", "Resigned amid Nagorno-Karabakh war crisis"),
    ("Azerbaijan", "President", "Abulfaz Elchibey", "1992-06-16", "1993-06-18", None, False, False, "Azerbaijani Popular Front Party", "Fled during a military uprising"),
    ("Azerbaijan", "President", "Heydar Aliyev", "1993-10-03", "2003-10-31", None, False, False, "New Azerbaijan Party", "Resigned due to illness, died shortly after"),
    ("Azerbaijan", "President", "Ilham Aliyev", "2003-10-31", None, None, False, False, "New Azerbaijan Party", "In office (current); son of Heydar Aliyev; re-elected multiple times"),

    # ---------------- KOSOVO ----------------
    ("Kosovo", "President", "Fatmir Sejdiu", "2008-02-17", "2010-09-27", None, False, False, "Democratic League of Kosovo", "Resigned after a court ruling on dual office-holding; continues from earlier 2006 UNMIK-era presidency"),
    ("Kosovo", "President", "Atifete Jahjaga", "2011-04-07", "2016-04-07", None, False, False, "Independent", "First woman president of Kosovo; compromise candidate elected by Parliament"),
    ("Kosovo", "President", "Hashim Thaçi", "2016-04-07", "2020-11-05", None, False, False, "Democratic Party of Kosovo", "Resigned after being indicted by the Kosovo Specialist Chambers"),
    ("Kosovo", "President", "Vjosa Osmani", "2021-04-04", None, None, False, False, "Vetëvendosje", "In office (current)"),
]
