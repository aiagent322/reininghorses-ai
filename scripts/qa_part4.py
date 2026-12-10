"""Tell-me-about questions for riders and horses with interviews or features on YouTube.

Facts come only from NRHA pages: Million-Dollar Earners tables (data/mde.json), Historic Milestones,
the Hall of Fame roster, and NRHA's 2026 announcements. Where NRHA's pages disagree, the answer says so.
Every earnings-tier claim is asserted against data/mde.json when this module loads.
"""
import json
from pathlib import Path
from qa_core import q

ROOT = Path(__file__).resolve().parents[1]
MDE = json.loads((ROOT / 'data/mde.json').read_text(encoding='utf-8'))
_W = {'Million': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8, 'Nine': 9, 'Ten': 10,
      'Eleven': 11, 'Twelve': 12, 'Thirteen': 13, 'Fourteen': 14, 'Fifteen': 15, 'Sixteen': 16, 'Seventeen': 17,
      'Eighteen': 18}


def tier(name, kind, n):
    """Year NRHA's earners page lists `name` at the n-million tier of `kind` (Riders, Sires, Dams, Owners)."""
    yrs = [int(r[0]) for k, v in MDE.items() if k.split()[0] in _W and _W[k.split()[0]] == n and k.endswith(kind)
           for r in v if r[1] == name]
    assert len(yrs) == 1, (name, kind, n, yrs)
    return yrs[0]


def parents(name, kind):
    rows = [r for k, v in MDE.items() if k.endswith(kind) for r in v if r[1] == name]
    ps = {tuple(r[2:4]) for r in rows}
    assert len(ps) == 1, (name, ps)
    return ps.pop()


def top(name, kind):
    best = max((_W[k.split()[0]], int(r[0])) for k, v in MDE.items() if k.endswith(kind) for r in v if r[1] == name)
    return best


R = {}
# ------------------------------------------------------------ RIDERS
assert [tier('Shawn Flarida', 'Riders', n) for n in (1, 2, 3, 4, 5, 6, 7, 8)] == [2003, 2006, 2008, 2011, 2013, 2017, 2022, 2026]
q('riders', 'tell-me-about-shawn-flarida', 'Tell me about Shawn Flarida',
  "Shawn Flarida is a 2011 NRHA Hall of Fame inductee, the 2002 World Equestrian Games individual gold medalist and an $8 million rider on NRHA's earners page.",
  ["NRHA's Hall of Fame roster lists Shawn Flarida in the class of 2011. NRHA's Historic Milestones list the first-ever individual reining medalists at the World Equestrian Games in 2002 as Shawn Flarida, gold, Tom McCutcheon, silver, and Shawna Sapergia of Canada, bronze.",
   "The milestones call him the first Three Million Dollar Rider (2008), the first Four Million Dollar Rider (2010), NRHA's first Five Million Dollar Rider (2013) and its first Six Million Dollar Rider (2017). The Million-Dollar Earners page lists him at $1 million in 2003, $2 million in 2006, $3 million in 2008, $4 million in 2011, $5 million in 2013, $6 million in 2017, $7 million in 2022 and $8 million in 2026, so the two pages differ by a year on the $4 million mark.",
   "In 2008 the milestones say Wimpys Little Chic and Shawn Flarida became the first horse and rider to win the NRHA Open Futurity, the NRBC Open and the NRHA Open Derby consecutively. In 2012 Spooks Gotta Whiz won the Level 4 Open at the NRBC and the NRHA Derby with Flarida."],
  ['hof', 'mile', 'mde'], label='Tell Me About Shawn Flarida')

assert [tier('Andrea Fappani', 'Riders', n) for n in range(1, 11)] == [2006, 2010, 2012, 2015, 2017, 2020, 2021, 2023, 2024, 2025]
q('riders', 'tell-me-about-andrea-fappani', 'Tell me about Andrea Fappani',
  "Andrea Fappani is a 2024 NRHA Hall of Fame inductee, the first international Open Futurity winner (2001) and the only $10 million rider on NRHA's earners page.",
  ["NRHA's Hall of Fame roster lists Andrea Fappani in the class of 2024. The milestones page says that in 2001 he became the first international rider to win the NRHA Open Futurity.",
   "The Million-Dollar Earners page lists him at $1 million in 2006, $2 million in 2010, $3 million in 2012, $4 million in 2015, $5 million in 2017, $6 million in 2020, $7 million in 2021, $8 million in 2023, $9 million in 2024 and $10 million in 2025, the only rider in its Ten Million Dollar table. The milestones page says he became NRHA's second Three Million Dollar Rider in 2012, the first member past $7 million in lifetime earnings in 2021 (making him the All Time Leading Rider), the first $8 million rider in 2023 and the first $9 million rider in 2024.",
   "The milestones also list All Bettss Are Off, ridden by Fappani and owned by Arcese Quarter Horses USA, as the 2020 NRHA Futurity Level 4 Open champion, winning $250,000."],
  ['hof', 'mile', 'mde'], label='Tell Me About Andrea Fappani')

assert [tier('Tim McQuay', 'Riders', n) for n in (1, 2, 3)] == [1997, 2005, 2012]
q('riders', 'tell-me-about-tim-mcquay', 'Tell me about Tim McQuay',
  "Tim McQuay is a 2000 NRHA Hall of Fame inductee and was the first Two Million Dollar Rider, in 2005. He took silver at the 2006 World Equestrian Games.",
  ["NRHA's Hall of Fame roster lists Tim McQuay in the class of 2000. The Million-Dollar Earners page lists him at $1 million in 1997, second only to Bill Horn, $2 million in 2005 and $3 million in 2012, and as a Million Dollar Owner in 2007.",
   "The milestones page says McQuay became the first Two Million Dollar Rider at the 2005 NRHA Futurity in Oklahoma City. At the 2006 FEI World Equestrian Games in Aachen, Germany, it lists him as the silver medalist after a runoff for gold.",
   "In 2008 the milestones say father and daughter Tim McQuay and Mandy McCutcheon won the Open and Non Pro divisions of the NRHA Futurity. They also list the 2015 Derby Level 4 Non Pro champion, Cade McCutcheon, on Custom Made Gun, owned by McQuay Stables Inc."],
  ['hof', 'mile', 'mde'], label='Tell Me About Tim McQuay')

assert [tier('Mandy McCutcheon', 'Riders', n) for n in (1, 2, 3, 4)] == [2007, 2014, 2021, 2026]
assert (tier('Mandy McCutcheon', 'Owners', 1), tier('Mandy McCutcheon', 'Owners', 2)) == (2016, 2022)
q('riders', 'tell-me-about-mandy-mccutcheon', 'Tell me about Mandy McCutcheon',
  "Mandy McCutcheon is a 2011 NRHA Hall of Fame inductee and was the first Non Pro and first woman to become a Million Dollar Rider, in 2007.",
  ["NRHA's Hall of Fame roster lists Mandy McCutcheon in the class of 2011. The milestones page says that in 2007 she became the first non pro and first woman to reach Million Dollar Rider status, NRHA's tenth.",
   "The Million-Dollar Earners page lists her at $1 million in 2007, $2 million in 2014, $3 million in 2021 and $4 million in 2026, and as a Million Dollar Owner in 2016 and a Two Million Dollar Owner in 2022.",
   "The milestones say she and her father Tim McQuay won the Non Pro and Open divisions of the 2008 NRHA Futurity. In 2020 they list her as the Non Pro Level 4 Futurity champion on Shining at Nite, a title that paid $60,000."],
  ['hof', 'mile', 'mde'], label='Tell Me About Mandy McCutcheon')

assert (tier('Tom McCutcheon', 'Riders', 1), tier('Tom McCutcheon', 'Riders', 2)) == (2006, 2022)
assert (tier('Tom McCutcheon', 'Owners', 1), tier('Tom McCutcheon', 'Owners', 2)) == (2017, 2023)
q('riders', 'tell-me-about-tom-mccutcheon', 'Tell me about Tom McCutcheon',
  "Tom McCutcheon is a 2026 NRHA Hall of Fame inductee, a two-time World Equestrian Games team gold medalist and a Two Million Dollar Rider and Owner.",
  ["NRHA's 2026 Hall of Fame announcement lists Tom McCutcheon among the inductees. It calls him a two-time World Equestrian Games Team Gold Medalist, an Individual World Champion, an NRHA Two Million Dollar Rider and Two Million Dollar Owner, an AQHA World Champion and an NRBC Champion.",
   "The announcement says he was instrumental in creating the National Reining Breeders Classic, co-founded the Legacy Sale, served multiple terms on the NRHA Executive Committee and Board of Directors, and helped develop the NRHA Foal Nomination Program.",
   "NRHA's milestones list him as the silver medalist in the first individual reining medals at the 2002 World Equestrian Games and the gold medalist, on Gunners Special Nite, at the 2010 games in Lexington, Kentucky. The earners page lists him at $1 million as a rider in 2006 and $2 million in 2022, and as an owner at $1 million in 2017 and $2 million in 2023."],
  ['hof26', 'mile', 'mde'], label='Tell Me About Tom McCutcheon')

assert [tier('Cade McCutcheon', 'Riders', n) for n in (1, 2, 3)] == [2019, 2023, 2025]
q('riders', 'tell-me-about-cade-mccutcheon', 'Tell me about Cade McCutcheon',
  "Cade McCutcheon is a $3 million rider on NRHA's earners page who, at 15, became the youngest NRHA Derby Level 4 Non Pro champion in 2015.",
  ["The Million-Dollar Earners page lists Cade McCutcheon at $1 million in 2019, $2 million in 2023 and $3 million in 2025.",
   "NRHA's milestones say that in 2015 Cade McCutcheon, 15, became the youngest NRHA Derby Level 4 Non Pro champion, on Custom Made Gun, owned by McQuay Stables Inc.",
   "NRHA's pages read here do not give his Hall of Fame status or other biography."],
  ['mile', 'mde'], label='Tell Me About Cade McCutcheon')

assert [tier('Casey Deary', 'Riders', n) for n in range(1, 7)] == [2015, 2020, 2022, 2023, 2025, 2025]
q('riders', 'tell-me-about-casey-deary', 'Tell me about Casey Deary',
  "Casey Deary is listed at $6 million on NRHA's earners page, rode the 2021 Futurity champion Ten Thirty and rode Down Right Amazing past $1 million in earnings.",
  ["The Million-Dollar Earners page lists Casey Deary at $1 million in 2015, $2 million in 2020, $3 million in 2022, $4 million in 2023 and both $5 million and $6 million in 2025.",
   "NRHA's milestones say that in 2021 the Futurity Level 4 Open championship paid $350,000 for the first time, won by Ten Thirty and Casey L. Deary for Rancho El Fortin. In 2025 they say Down Right Amazing, ridden by Casey Deary, became the first horse in NRHA history to cross $1 million in total earnings."],
  ['mile', 'mde'], label='Tell Me About Casey Deary')

assert [tier('Craig Schmersal', 'Riders', n) for n in range(1, 6)] == [2005, 2010, 2014, 2018, 2023]
q('riders', 'tell-me-about-craig-schmersal', 'Tell me about Craig Schmersal',
  "Craig Schmersal is a $5 million rider on NRHA's earners page, listed in 2023, and won individual silver at the 2010 World Equestrian Games.",
  ["The Million-Dollar Earners page lists Craig Schmersal at $1 million in 2005, $2 million in 2010, $3 million in 2014, $4 million in 2018 and $5 million in 2023.",
   "NRHA's milestones list the 2010 individual medalists at the FEI World Equestrian Games in Lexington, Kentucky as Tom McCutcheon on Gunners Special Nite, gold, Craig Schmersal on Mister Montana Nic, silver, and Duane Latimer on Dun Playin Tag, bronze."],
  ['mile', 'mde'], label='Tell Me About Craig Schmersal')

assert [tier('Jason Vanlandingham', 'Riders', n) for n in range(1, 6)] == [2015, 2020, 2023, 2024, 2025]
q('riders', 'tell-me-about-jason-vanlandingham', 'Tell me about Jason Vanlandingham',
  "Jason Vanlandingham is a $5 million rider on NRHA's earners page and won all three major North American events with Not Ruf At All and A Vintage Smoke.",
  ["The Million-Dollar Earners page lists Jason Vanlandingham at $1 million in 2015, $2 million in 2020, $3 million in 2023, $4 million in 2024 and $5 million in 2025.",
   "NRHA's milestones say Not Ruf At All and Vanlandingham won the 2016 NRBC Level 4 Open with a 231, one of the highest scores in NRBC history, completing a trifecta of major-event Level 4 Open wins. In 2020 they say he crossed the Two Million Dollar Rider mark at the NRHA Derby on A Vintage Smoke, and that the pair were crowned champion of all three major North American events."],
  ['mile', 'mde'], label='Tell Me About Jason Vanlandingham')

assert [tier('Jordan Larson', 'Riders', n) for n in (1, 2, 3)] == [2011, 2015, 2023]
q('riders', 'tell-me-about-jordan-larson', 'Tell me about Jordan Larson',
  "Jordan Larson is a $3 million rider on NRHA's earners page, listed in 2023, and rode Spooks Gotta Whiz to the 2010 NRHA Futurity Open championship.",
  ["The Million-Dollar Earners page lists Jordan Larson at $1 million in 2011, $2 million in 2015 and $3 million in 2023.",
   "NRHA's milestones say Spooks Gotta Whiz won the NRHA Futurity Open Championship in 2010 with Jordan Larson, then won the Level 4 Open at the NRBC and the NRHA Derby in 2012 with Shawn Flarida, the first stallion to win all three of NRHA's major North American events."],
  ['mile', 'mde'], label='Tell Me About Jordan Larson')

assert (tier('Duane Latimer', 'Riders', 1), tier('Duane Latimer', 'Riders', 2)) == (2003, 2014)
q('riders', 'tell-me-about-duane-latimer', 'Tell me about Duane Latimer',
  "Duane Latimer is a Canadian horseman, 2006 World Equestrian Games individual gold medalist, Two Million Dollar Rider and 2026 Dale Wilkinson award recipient.",
  ["NRHA's August 2026 announcement names Duane Latimer a 2026 recipient of the Dale Wilkinson Lifetime Achievement Award, with Dan Huss. It says he was raised in a horse family in Canada, helped establish reining as an international sport over a career of more than four decades across North America and Europe, and is an NRHA Futurity Champion, NRHA Two Million Dollar Rider, AQHA World Champion and World Equestrian Games medalist.",
   "NRHA's milestones list him as the 2003 rider of The Great Whiz for the first $175,000 Open Futurity paycheck, the gold medalist at the 2006 World Equestrian Games in Aachen after a runoff, and the 2010 bronze medalist on Dun Playin Tag. The earners page lists him at $1 million in 2003 and $2 million in 2014."],
  ['lifeach', 'mile', 'mde'], label='Tell Me About Duane Latimer')

q('riders', 'tell-me-about-dan-huss', 'Tell me about Dan Huss',
  "Dan Huss is a 2026 Dale Wilkinson Lifetime Achievement recipient, a 2018 World Equestrian Games team gold and individual silver medalist and an educator.",
  ["NRHA's August 2026 announcement says Dan Huss attended Findlay College in 1979, where he studied under Dale Wilkinson, and later spent 19 years on the faculty of what is now the University of Findlay.",
   "It lists the 1987 NRHA Futurity Limited Open Championship, the 2018 World Equestrian Games Team Gold Medal and Individual Silver Medal and the 2021 NRHA Futurity Professionals Tournament Championship among his accomplishments. It also says his bridleless run at the 2018 AQHA World Championship Show, after an equipment malfunction, became one of the sport's most widely shared moments."],
  ['lifeach'], label='Tell Me About Dan Huss')

q('riders', 'tell-me-about-bob-loomis', 'Tell me about Bob Loomis',
  "NRHA's Hall of Fame roster lists Bob Loomis in the class of 1992. The NRHA pages read give no biography beyond that listing.",
  ["NRHA's Hall of Fame roster lists Bob Loomis in the class of 1992, in its people section. The Million-Dollar Earners tables and the milestones page do not name him, and no NRHA page read for this site carries a biography.",
   "Because of that, this page states nothing else about him. The video titles below are the added context."],
  ['hof'], label='Tell Me About Bob Loomis')

q('riders', 'tell-me-about-bill-horn', 'Tell me about Bill Horn',
  "Bill Horn was inducted into the NRHA Hall of Fame in 1992 and, per NRHA's milestones, was named the first Million Dollar Rider in 1995 at the Futurity.",
  ["NRHA's Hall of Fame roster lists Bill Horn in the class of 1992. NRHA's Million-Dollar Earners page says he was one of the sport's founding members and leading riders, and the first person to win over $1,000,000 in NRHA competition, in 1995. The milestones page says he was named the first Million Dollar Rider at the NRHA Futurity in Oklahoma City.",
   "The roster also lists Paul Horn in the class of 1988. The NRHA pages read do not say whether they are related."],
  ['hof', 'mile', 'mde'], label='Tell Me About Bill Horn')

# ------------------------------------------------------------ HORSES
_p = parents('Topsail Whiz', 'Sires'); assert _p == ('Topsail Cody', 'Jeanie Whiz Bar')
assert (tier('Topsail Whiz', 'Sires', 1), tier('Topsail Whiz', 'Sires', 13)) == (2001, 2024)
q('horses', 'tell-me-about-topsail-whiz', 'Tell me about Topsail Whiz',
  "Topsail Whiz, a 2003 NRHA Hall of Fame horse by Topsail Cody, was the first sire to reach $12 million in earnings and is listed at $13 million in 2024.",
  ["NRHA's Hall of Fame roster lists Topsail Whiz in the class of 2003. The Million-Dollar Earners page shows him by Topsail Cody out of Jeanie Whiz Bar, listed at $1 million as a sire in 2001 and at $13 million in 2024.",
   "NRHA's milestones track him as a sire: Two Million Dollar Sire in 2003, NRHA's number one Leading Sire in 2008, the first Seven Million Dollar Sire in 2010, the first Eight Million in 2011, the first Nine Million in 2012, the first Ten Million in 2014, the first 11 Million in 2016 and the first 12 Million in 2018.",
   "The milestones also say his son Conquistador Whiz became NRHA's 20th Million Dollar Sire in 2011 and its first third-generation Million Dollar Sire, since both his sire Topsail Whiz and grandsire Topsail Cody also earned that status."],
  ['hof', 'mile', 'mde'], label='Tell Me About Topsail Whiz')

assert [tier('Gunnatrashya', 'Sires', n) for n in (5, 10, 15)] == [2021, 2023, 2025]
assert parents('Gunnatrashya', 'Sires') == ('Gunner', 'Natrasha')
assert (tier('Gunnatrashya', 'Sires', 1), tier('Gunnatrashya', 'Sires', 18)) == (2017, 2026)
q('horses', 'tell-me-about-gunnatrashya', 'Tell me about Gunnatrashya',
  "Gunnatrashya, by Gunner out of Natrasha, is a 2023 NRHA Hall of Fame horse and the only sire listed at $18 million on NRHA's earners page, in 2026.",
  ["NRHA's Hall of Fame roster lists Gunnatrashya in the class of 2023. The Million-Dollar Earners page shows him by Gunner out of Natrasha and lists him at $1 million as a sire in 2017, $5 million in 2021, $10 million in 2023, $15 million in 2025 and $18 million in 2026.",
   "He is the only sire in its Seventeen and Eighteen Million Dollar tables."],
  ['hof', 'mde'], label='Tell Me About Gunnatrashya')

assert parents('Gunner', 'Sires') == ('Colonelfourfreckle', 'Katie Gun')
assert (tier('Gunner', 'Sires', 1), tier('Gunner', 'Sires', 16)) == (2007, 2026)
q('horses', 'tell-me-about-gunner', 'Tell me about Gunner',
  "Gunner, by Colonelfourfreckle out of Katie Gun, is a 2003 NRHA Hall of Fame horse and the first $15 million sire, listed at $16 million in 2026.",
  ["NRHA's Hall of Fame roster lists Gunner in the class of 2003. The Million-Dollar Earners page shows him by Colonelfourfreckle out of Katie Gun and lists him at $1 million as a sire in 2007 and at $16 million in 2026.",
   "NRHA's milestones say Gunner became NRHA's first 15 Million Dollar Sire in 2024. His son Gunnatrashya is listed above him at $18 million."],
  ['hof', 'mile', 'mde'], label='Tell Me About Gunner')

assert parents('Spooks Gotta Whiz', 'Sires') == ('Spooks Gotta Gun', 'Prettywhizprettydoes')
assert (tier('Spooks Gotta Whiz', 'Sires', 1), tier('Spooks Gotta Whiz', 'Sires', 16)) == (2018, 2026)
q('horses', 'tell-me-about-spooks-gotta-whiz', 'Tell me about Spooks Gotta Whiz',
  "Spooks Gotta Whiz is a 2022 NRHA Hall of Fame horse and the first stallion to win the Futurity, Derby and NRBC, and is listed at $16 million as a sire.",
  ["NRHA's Hall of Fame roster lists Spooks Gotta Whiz in the class of 2022. The Million-Dollar Earners page shows him by Spooks Gotta Gun out of Prettywhizprettydoes, listed at $1 million as a sire in 2018 and $16 million in 2026.",
   "NRHA's milestones say he won the NRHA Futurity Open Championship in 2010 with Jordan Larson, then the Level 4 Open at the NRBC and the NRHA Derby in 2012 with Shawn Flarida, and call him the first stallion to win all three of NRHA's major North American events."],
  ['hof', 'mile', 'mde'], label='Tell Me About Spooks Gotta Whiz')

assert parents('Wimpys Little Chic', 'Dams') == ('Wimpys Little Step', 'Collena Chic Olena')
assert (tier('Wimpys Little Chic', 'Dams', 1), tier('Wimpys Little Chic', 'Dams', 2)) == (2020, 2024)
q('horses', 'tell-me-about-wimpys-little-chic', 'Tell me about Wimpys Little Chic',
  "Wimpys Little Chic, a 2012 NRHA Hall of Fame horse, swept the Futurity, NRBC and Derby in 2008 with Shawn Flarida and became the first $2 million dam.",
  ["NRHA's Hall of Fame roster lists Wimpys Little Chic in the class of 2012. The Million-Dollar Earners page shows her by Wimpys Little Step out of Collena Chic Olena.",
   "NRHA's milestones say she and Shawn Flarida were the first horse and rider to win the NRHA Open Futurity, NRBC Open and NRHA Open Derby consecutively (2008), that she was the first horse past $400,000 in lifetime earnings (2009) and the first past $500,000 (2010), ridden by Flarida and owned by Arcese Quarter Horses USA.",
   "As a broodmare, the earners page lists her at $1 million in 2020 and $2 million in 2024. The milestones page says she became the first $2 Million Dam in 2023, so the two pages differ by a year."],
  ['hof', 'mile', 'mde'], label='Tell Me About Wimpys Little Chic')

assert parents('Wimpys Little Step', 'Sires') == ('Nu Chex To Cash', 'Leolita Step')
assert (tier('Wimpys Little Step', 'Sires', 1), tier('Wimpys Little Step', 'Sires', 14)) == (2008, 2026)
q('horses', 'tell-me-about-wimpys-little-step', 'Tell me about Wimpys Little Step',
  "Wimpys Little Step is a 2011 NRHA Hall of Fame horse by Nu Chex To Cash, listed at $14 million as a sire in 2026 and sire of Wimpys Little Chic.",
  ["NRHA's Hall of Fame roster lists Wimpys Little Step in the class of 2011. The Million-Dollar Earners page shows him by Nu Chex To Cash out of Leolita Step, listed at $1 million as a sire in 2008 and $14 million in 2026.",
   "NRHA's milestones call him the youngest Two Million Dollar Sire to that date in 2010, the youngest Four Million Dollar Sire in 2012 and a Five Million Dollar Sire in 2013. The earners page shows Wimpys Little Chic as his daughter."],
  ['hof', 'mile', 'mde'], label='Tell Me About Wimpys Little Step')

assert [tier('Magnum Chic Dream', 'Sires', n) for n in (5, 10)] == [2018, 2023]
assert parents('Magnum Chic Dream', 'Sires') == ('Smart Chic Olena', 'Sailin Barbee')
assert (tier('Magnum Chic Dream', 'Sires', 1), tier('Magnum Chic Dream', 'Sires', 15)) == (2010, 2026)
q('horses', 'tell-me-about-magnum-chic-dream', 'Tell me about Magnum Chic Dream',
  "Magnum Chic Dream is a 2016 NRHA Hall of Fame horse by Smart Chic Olena, listed at $1 million as a sire in 2010 and at $15 million in 2026.",
  ["NRHA's Hall of Fame roster lists Magnum Chic Dream in the class of 2016. The Million-Dollar Earners page shows him by Smart Chic Olena out of Sailin Barbee.",
   "It lists him as a sire at $1 million in 2010, $5 million in 2018, $10 million in 2023 and $15 million in 2026. NRHA's milestones do not mention him."],
  ['hof', 'mde'], label='Tell Me About Magnum Chic Dream')

assert [tier('Smart Spook', 'Sires', n) for n in (5,)] == [2018]
assert parents('Smart Spook', 'Sires') == ('Smart Chic Olena', 'Sugarplum Spook')
assert (tier('Smart Spook', 'Sires', 1), tier('Smart Spook', 'Sires', 9)) == (2012, 2025)
q('horses', 'tell-me-about-smart-spook', 'Tell me about Smart Spook',
  "Smart Spook is a 2015 NRHA Hall of Fame horse by Smart Chic Olena out of Sugarplum Spook, listed at $9 million as a sire in 2025.",
  ["NRHA's Hall of Fame roster lists Smart Spook in the class of 2015. The Million-Dollar Earners page shows him by Smart Chic Olena out of Sugarplum Spook, listed at $1 million as a sire in 2012, $5 million in 2018 and $9 million in 2025.",
   "NRHA's milestones do not mention him."],
  ['hof', 'mde'], label='Tell Me About Smart Spook')

assert parents('Hollywood Dun It', 'Sires') == ('Hollywood Jac 86', 'Blossom Berry')
assert (tier('Hollywood Dun It', 'Sires', 1), tier('Hollywood Dun It', 'Sires', 6)) == (1997, 2010)
q('horses', 'tell-me-about-hollywood-dun-it', 'Tell me about Hollywood Dun It',
  "Hollywood Dun It, a 2000 NRHA Hall of Fame horse by Hollywood Jac 86, was the first $3 million sire and the first $5 million sire, and is listed to $6 million.",
  ["NRHA's Hall of Fame roster lists Hollywood Dun It in the class of 2000. The Million-Dollar Earners page shows him by Hollywood Jac 86 out of Blossom Berry, listed at $1 million as a sire in 1997 and $6 million in 2010.",
   "NRHA's milestones say Hollywood Dun It became the first Three Million Dollar Sire in 2002 and the first NRHA Five Million Dollar Sire in 2007."],
  ['hof', 'mile', 'mde'], label='Tell Me About Hollywood Dun It')

assert parents('Ebony Shines', 'Dams') == ('Shining Spark', 'Ebony Whiz')
assert tier('Ebony Shines', 'Dams', 1) == 2018
q('horses', 'tell-me-about-ebony-shines', 'Tell me about Ebony Shines',
  "Ebony Shines, by Shining Spark out of Ebony Whiz, is a 2016 NRHA Hall of Fame horse and was named NRHA's first Million Dollar Dam in 2018.",
  ["NRHA's Hall of Fame roster lists Ebony Shines in the class of 2016. NRHA's milestones list her as the first Million Dollar Dam in 2018, and the Million Dollar Dams table starts with her, by Shining Spark out of Ebony Whiz.",
   "NRHA's pages read give no other biography for her."],
  ['hof', 'mile', 'mde'], label='Tell Me About Ebony Shines')

assert [tier('Custom Crome', 'Sires', n) for n in (2, 3)] == [2009, 2012]
assert parents('Custom Crome', 'Sires') == ('Chrome Plated Jac', 'Another Greyhound')
assert (tier('Custom Crome', 'Sires', 1), tier('Custom Crome', 'Sires', 4)) == (2005, 2016)
q('horses', 'tell-me-about-custom-crome', 'Tell me about Custom Crome',
  "Custom Crome, by Chrome Plated Jac out of Another Greyhound, is a 2009 NRHA Hall of Fame horse listed at $4 million as a sire in 2016.",
  ["NRHA's Hall of Fame roster lists Custom Crome in the class of 2009. The Million-Dollar Earners page shows him by Chrome Plated Jac out of Another Greyhound, listed at $1 million as a sire in 2005, $2 million in 2009, $3 million in 2012 and $4 million in 2016.",
   "NRHA's milestones do not mention him."],
  ['hof', 'mde'], label='Tell Me About Custom Crome')

assert parents('Not Ruf At All', 'Sires') == ('A Sparkling Vintage', 'All Ruffed Up')
assert (tier('Not Ruf At All', 'Sires', 1), tier('Not Ruf At All', 'Sires', 2)) == (2021, 2024)
q('horses', 'tell-me-about-not-ruf-at-all', 'Tell me about Not Ruf At All',
  "Not Ruf At All, by A Sparkling Vintage, won the Futurity, Derby and NRBC Level 4 Opens with Jason Vanlandingham and is listed at $2 million as a sire.",
  ["NRHA's milestones say Not Ruf At All and Jason Vanlandingham won the 2016 NRBC Level 4 Open with a score of 231, one of the highest in NRBC history, completing a trifecta of major-event Level 4 Open wins. The milestones name the three wins as the 2013 NRHA Futurity, the 2014 NRHA Derby and the NRBC.",
   "The Million-Dollar Earners page shows him by A Sparkling Vintage out of All Ruffed Up, listed at $1 million as a sire in 2021 and $2 million in 2024."],
  ['mile', 'mde'], label='Tell Me About Not Ruf At All')

assert (parents('A Vintage Smoke', 'Sires'), tier('A Vintage Smoke', 'Sires', 1)) == (('A Sparkling Vintage', 'Lady Smoke Peppy'), 2026)
q('horses', 'tell-me-about-a-vintage-smoke', 'Tell me about A Vintage Smoke',
  "A Vintage Smoke, by A Sparkling Vintage, was crowned champion of all three major North American events with Jason Vanlandingham in 2020.",
  ["NRHA's milestones say that at the 2020 NRHA Derby, Jason Vanlandingham crossed the Two Million Dollar Rider milestone on A Vintage Smoke, which helped push his sire A Sparkling Vintage over the Two Million Dollar Sire mark, and that the pair were crowned champion of all three major North American events.",
   "The Million-Dollar Earners page shows him by A Sparkling Vintage out of Lady Smoke Peppy, listed at $1 million as a sire in 2026."],
  ['mile', 'mde'], label='Tell Me About A Vintage Smoke')

q('horses', 'tell-me-about-down-right-amazing', 'Tell me about Down Right Amazing',
  "Down Right Amazing, ridden by Casey Deary, became the highest-earning horse in NRHA history in 2024 and the first to cross $1 million in total earnings in 2025.",
  ["NRHA's milestones list two entries: in 2024 Down Right Amazing became the highest-earning horse in NRHA history, and in 2025 Down Right Amazing, ridden by Casey Deary, became the first horse in NRHA history to cross $1 million in total earnings.",
   "The earners page names no horse at the $1 million level in these tables, and NRHA's pages read give no breeding or other biography."],
  ['mile'], label='Tell Me About Down Right Amazing')

if __name__ == '__main__':
    from qa_core import QA
    for x in QA:
        if x['cat'] in ('riders', 'horses') and not 120 <= len(x['short']) <= 160:
            print(len(x['short']), x['slug'])
