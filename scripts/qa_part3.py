"""Classes, membership, events, records and youth questions.

Facts: 2026 NRHA Handbook (Show Rules, Youth rules), NRHA milestones, Million-Dollar Earners,
Breeder Portal, Apprentice, Buy A Pro and Entry Level pages. Record tables come from data/mde.json,
parsed from nrha.com/million-dollar-earners/ on December 10, 2026.
"""
import json
from pathlib import Path
from qa_core import q

ROOT = Path(__file__).resolve().parents[1]
MDE = json.loads((ROOT / 'data/mde.json').read_text(encoding='utf-8'))

# ---------------------------------------------------------------- CLASSES
q('classes', 'what-are-the-nrha-competition-categories', 'What are the NRHA competition categories?',
  "NRHA groups classes into Categories 1 to 13: Cat 1 and 5 ancillary, Cat 2 and 6 aged events, Cat 3 youth, Cat 9 freestyle, Cat 10 entry level, and more.",
  ["The Show Rules sort NRHA classes into thirteen categories. Category 1 is approved ancillary classes, to which World Champion and Top Ten awards apply. Category 2 is approved Aged Shows such as the Futurity and Derby, and is not for World Champion and Top Ten awards. Category 3 is youth classes. Category 4 is breed-restricted classes and Para-Reining. Category 5 is other ancillary classes, not for World Champion or Top Ten awards.",
   "Category 6 is closed aged shows, Category 7 is Affiliate Championship classes, Category 8 is International and National Governing Body competitions, Category 9 is Freestyle, and Category 10 is entry level classes. Category 11 and 13 cover approved classes that do not match another category, and Category 12 covers Nominator Incentive earnings.",
   "Eligibility takes effect January 1 each year and runs through December 31."],
  ['show'], label='NRHA Competition Categories')

q('classes', 'what-are-level-1-to-level-4-in-nrha', 'What are Level 1, 2, 3 and 4 classes?',
  "Levels 1 to 4 are the stair-step Open and Non Pro divisions in aged events (Categories 2 and 6). Level 4 is the top; eligibility sets which you can enter.",
  ["The Show Rules list Level 4, Level 3, Level 2 and Level 1 divisions in both Open and Non Pro for Category 2 and Category 6 aged shows. An NRHA aged show must offer at least one Level 4 Open and one Level 4 Non Pro class.",
   "NRHA's About page explains that as riders progress they move through a series of stair-stepped class levels that help level the field, and that NRHA maintains eligibility lists so exhibitors can see which events they qualify for. NRHA's milestones list the numbered level system as starting in 2009 for non pro and open divisions at Category 2 and 6 events. Current eligibility limits are in NRHA's Eligibility Policy."],
  ['show', 'about', 'mile', 'elig'], label='What Are Level 1 to Level 4 Classes?')

q('classes', 'how-does-nrha-eligibility-work', 'How does NRHA eligibility work?',
  "Eligibility runs January 1 to December 31, and money earned through December 15 sets it for the next season. Showing in an ineligible class forfeits earnings.",
  ["The Show Rules say eligibility is effective January 1 of each year and exhibitors and horses keep it through December 31. Money earned through December 15 is used to determine both horse and rider eligibility for the next show season.",
   "If eligibility limits are passed during the year, the exhibitor can finish the year in that class or division. Anyone competing in a class they or their horse is ineligible for is fined for a first offense, may be fined again for a second after notice, and forfeits the earnings, which go to the show for redistribution.",
   "Owners and riders are responsible for knowing official earnings and eligibility. NRHA's Eligibility page points members to the Eligibility Tool in ReinerSuite and publishes the current Eligibility Policy. It notes that Novice Horse eligibility is based on the horse's NRHA earnings, not the rider's."],
  ['show', 'elig'], label='How Does NRHA Eligibility Work?')

q('classes', 'what-is-a-non-pro-in-nrha', 'What is a Non Pro in NRHA?',
  "A Non Pro has not won over $200,000 in Open reining and has taken no pay for training, showing or instruction in the three years before applying.",
  ["The Show Rules define a Non Pro as a person who, at the time of the Non Pro application and Declaration, has not won more than $200,000 in Open reining competition (Categories 1, 2 and 6), and who in the three years before applying has not received remuneration for training or showing astride in any equine discipline, or for giving instruction on the showing or training of a performance horse.",
   "A Non Pro must also avoid those prohibited activities while holding the card. The Handbook defines remuneration as money, pay or financial gain for work, or goods, services or discounts in return for work. Occasional, irregular encouragement among Non Pros is not instruction as long as it is not done for pay.",
   "A member applies with a Non Pro Declaration and a one-time fee along with membership dues."],
  ['show'], label='What Is a Non Pro in NRHA?')

q('classes', 'what-is-a-rookie-class-in-reining', 'What are the NRHA Rookie classes?',
  "Rookie Level 1 and Level 2 (Category 5) are one-handed Non Pro classes where riders may use a horse without the Non Pro ownership restrictions.",
  ["The Show Rules list Rookie Level 1 and Rookie Level 2 as Category 5 ancillary classes that require a Non Pro membership. Riders may use a horse without the ownership restrictions that apply in Non Pro classes, and horses are shown one handed. Rookie Level 2 can run only with Rookie Level 1 or Prime Time Rookie, and a show must offer Rookie Level 1 to hold a Rookie Level 2.",
   "Prime Time Rookie is for people 50 and older and must run with a regular Rookie class. Rookie Professional is a separate Category 1 class that can run concurrently with Open, Intermediate Open or Limited Open and requires a Professional membership. Youth may not show in Rookie Professional."],
  ['show', 'hb'], label='What Are the NRHA Rookie Classes?')

q('classes', 'what-are-prime-time-masters-and-legends-classes', 'What are Prime Time, Masters and Legends classes?',
  "Prime Time is for riders 50 and older, Masters Non Pro is 60 and older and Legends Non Pro is 70 and older, with age counted as of January 1.",
  ["The Show Rules set the age cutoffs by January 1 of the current year: Prime Time Open and Prime Time Non Pro are for people 50 and older, Masters Non Pro is for people 60 and older, and Legends Non Pro is for people 70 and older.",
   "Rules differ by category. Money won in the Category 1 Prime Time Open class does not count toward World Champion awards, and ancillary Legends Non Pro classes do not count as a top ten class. NRHA's milestones list Prime Time classes first approved at the Futurity in 2000, Prime Time Open and Prime Time Rookie debuting in 2004, and Masters Non Pro offered starting in 2013."],
  ['show', 'mile'], label='Prime Time, Masters and Legends Classes')

q('classes', 'what-is-an-nrha-aged-show', 'What is an NRHA aged show?',
  "An aged show restricts horses by age only (a closed aged show adds other limits). It needs at least $2,000 added and a Level 4 Open and Level 4 Non Pro class.",
  ["The Show Rules say aged shows are restricted by the horse's age only, while closed aged shows are restricted by age and another provision, such as a foal enrollment program or breeders incentive. Futurities and derbies are the examples the Handbook gives for Category 2.",
   "An NRHA aged show must offer at least one Level 4 Open and one Level 4 Non Pro class, and must have a minimum of $2,000 in added money. The added money for a level cannot exceed that of any higher level. Show management keeps and remits the standard 5% show fee to NRHA.",
   "Closed aged shows are Category 6 and require entry using specific criteria, such as stallion subscriptions of three or more stallions, foal nomination, or breed or gender restrictions."],
  ['show'], label='What Is an NRHA Aged Show?')

q('classes', 'what-are-snaffle-bit-and-hackamore-classes', 'What are Snaffle Bit and Hackamore classes?',
  "They are Category 2 classes limited to 3, 4 and 5 year olds, ridden in a snaffle bit or hackamore, in Open or Non Pro, with two hands allowed.",
  ["The Show Rules list Snaffle Bit or Hackamore as Category 2 classes limited to 3, 4 and/or 5 year old horses, offered in combinations such as 3 year old; 3 and 4 year old; 4 and under; 5 and under; or 4 and 5 year old, in either Open or Non Pro divisions.",
   "The Rules for Judging allow two hands in Snaffle Bit and Hackamore classes. At aged events with $5,000 or less in added money in both open and non pro divisions, 3-year-olds may be shown one-handed in the bridle, two-handed in the bridle, or two-handed in a snaffle or hackamore. Above that level, the Handbook allows horses to be shown one-handed in the bridle or two-handed in the snaffle or hackamore. The hackamore and snaffle bit must meet the equipment definitions in the Handbook."],
  ['show', 'rfj'], label='Snaffle Bit and Hackamore Classes')

q('classes', 'what-is-an-amateur-derby-or-maturity', 'What are the Amateur Derby and Maturity classes?',
  "The Maturity is an aged event for older horses with age set by show management; the Amateur Derby is a Non Pro-only derby run alongside a Non Pro derby.",
  ["The Show Rules describe the Maturity as an aged event for older horses, with specific age requirements set by show management. No horse may be entered in both a Derby and a Maturity at the same show.",
   "The Amateur Derby requires a Non Pro membership and may only run concurrent with a Non Pro derby, which must offer at least a Level 4 and a Level 1 Non Pro class. To compete in the Amateur, a rider and horse must be cross-entered in at least one level of the concurrent non pro derby, and the Amateur's added money cannot exceed half the Level 4 added money or the Level 1 added money."],
  ['show'], label='Amateur Derby and Maturity Classes')

q('classes', 'what-is-a-novice-horse-class', 'What is a Novice Horse class?',
  "A Category 1 class based on the horse's NRHA earnings, not the rider's. It can be offered in Levels 1, 2 and 3 and in Open and Non Pro divisions.",
  ["The Show Rules list Novice Horse among the Category 1 classes and say it can be held in Levels 1, 2 and 3 and is also available in Open and Non Pro divisions.",
   "NRHA's Eligibility page notes that Novice Horse class eligibility is based on the horse's NRHA earnings, not the rider's earnings. NRHA's milestones list the first Novice Horse Derby at the 2011 NRHA Cowtown Classic in Fort Worth, Texas."],
  ['show', 'elig', 'mile'], label='What Is a Novice Horse Class?')

q('classes', 'what-is-the-single-purse-structure', 'What is a single purse structure in an aged show?',
  "One class, one purse and one entry fee for all levels. Riders can win only in tiers at or above their own level, so Level 4 riders must place near the top.",
  ["The Show Rules let show management use a Single Purse Structure for an aged show. It is one class with one purse and one entry fee that includes riders of all levels, not separate classes running concurrently. Eligibility only determines the payout tiers in which a rider can earn a check, and a rider's eligibility level is the lowest level in which they are eligible to compete.",
   "Four tiers of payouts are built within the full placing. A rider cannot win money in a tier below their level, so Level 4 riders must place at the top of the class to get a check, while Level 1 riders are eligible for every pay spot. In the Handbook's example of a class with 23 entries, the Level 4 tier is 1st to 3rd, Level 3 is 1st to 6th, and Level 2 is 1st to 9th."],
  ['show'], label='What Is a Single Purse Structure?')

q('classes', 'what-are-gelding-and-mare-incentive-classes', 'What are gelding and mare incentive classes?',
  "Gelding Incentive classes (Categories 2, 5, 6) and Mare Incentive classes (Categories 2 and 6) are side classes you enter only after entering the main class.",
  ["The Show Rules say Gelding Incentive can be offered in Category 2 or 6 classes and any ancillary class. Mare Incentive can be offered in any Category 2 or 6 class. Entry may be made only after entering the corresponding class, and the added money cannot be greater than the corresponding class. They may be jackpotted or have added money, and there may or may not be a judges fee.",
   "NRHA's milestones list the first Pfizer/NRHA Gelding Incentive in 2000 and Gelding Incentive classes debuting in 2004."],
  ['show', 'mile'], label='Gelding and Mare Incentive Classes')

q('classes', 'what-is-a-senior-horse-class', 'What is a Senior Horse class?',
  "A Category 5 class restricted to horses 6 years or older. The class must be FEI approved and can run in Open or Non Pro divisions.",
  ["The Show Rules list Senior Horse among the Category 5 ancillary classes. It is restricted to horses six years of age or older, the class must be FEI approved, and it can be run in either Open or Non Pro divisions."],
  ['show'], label='What Is a Senior Horse Class?')

# ---------------------------------------------------------------- MEMBERSHIP
q('membership', 'do-i-need-to-be-an-nrha-member-to-show', 'Do I need to be an NRHA member to show?',
  "Yes. All riders and owners of horses in NRHA approved competition must be members in good standing and show their card or ID number with entries.",
  ["The Show Rules require all riders and owners, including business entities, of horses in NRHA approved competition to be NRHA members in good standing. Every member gets a membership card with an ID number, which must be used in all official communication with NRHA, and the card or a photocopy must be shown to the show secretary when entering.",
   "New and renewing members can apply online or at any NRHA approved show, and receive a temporary card good for forty-five days. A member who arrives at a show without proof of membership must complete an application and pay dues and fees before entering. Entry forms must identify owners and riders by NRHA ID numbers and the horse by its competition license number."],
  ['show'], label='Do I Need NRHA Membership to Show?')

q('membership', 'what-nrha-membership-types-are-there', 'What types of NRHA membership are there?',
  "General, Professionals, Non Pro, Youth, Youth Non Pro, Life and Associate. Associate is for Entry Level and Para-Reining only and cannot vote.",
  ["The Show Rules list these membership categories. General is a non-competing membership for owners and breeders. Professionals is for people not eligible for a Non Pro card and requires a signed Professionals Code of Conduct. Non Pro is for non-professional riders and requires a Non Pro Declaration and one-time fee. Youth and Youth Non Pro are for youth members. Life members pay a one-time fee for lifetime membership.",
   "Associate membership is for people who want to show or enter horses in Category 10 (entry level) and/or Para-Reining classes only. It does not include the right to vote, nominate or officiate, or an NRHA Reiner print subscription.",
   "General, Professionals, Non Pro and Life members have full rights; the Handbook says General members have voting privileges."],
  ['show'], label='Types of NRHA Membership')

q('membership', 'what-is-an-nrha-competition-license', 'What is an NRHA competition license?',
  "A competition license identifies a horse in NRHA events. Entry forms must carry its number and the current owners; NRHA's milestones list the first one in 1989.",
  ["The Show Rules require the horse on an entry form to be identified with the correct competition license number, alongside the NRHA ID numbers of the owners and rider. Any deviation may affect NRHA earnings and awards records. To license, transfer or lease a horse, the individual or business must be an NRHA member in good standing.",
   "Competition licenses also record ownership for youth classes. NRHA's milestones list the first competition license issued in 1989 and 50,000 licenses issued by 2008. Horses do not need a competition license to show in Entry Level Ride & Slide, Green Level or Para-Reining shows."],
  ['show', 'mile', 'hb'], label='What Is an NRHA Competition License?')

q('membership', 'what-is-the-nrha-apprentice-program', 'What is the NRHA Apprentice Program?',
  "A 12-month program that lets a Non Pro learn, train and show as an Open rider under an NRHA Professional without the usual three-year wait to return to Non Pro.",
  ["NRHA says the Apprentice Program lets current Non Pros learn, train and show under a member of the NRHA Professionals as an Open rider, so they can explore becoming a Professional without the three-year wait if they decide to return to being a Non Pro. An apprentice may work under one or more Professionals at once or in turn during the twelve months.",
   "During the twelve consecutive months the individual may not show in Non Pro classes, and cannot re-apply for Non Pro status until the twelve months end. At the end they can remain an Open rider and give up Non Pro status, in which case previous Non Pro earnings are backed out, or re-apply for Non Pro status without waiting three years, with earnings made during the apprenticeship counting toward eligibility.",
   "NRHA's milestones list the Apprentice Program as initiated in 2005."],
  ['appr', 'mile'], label='What Is the NRHA Apprentice Program?')

q('membership', 'what-is-buy-a-pro', 'What is NRHA Buy A Pro?',
  "An online auction of training packages with NRHA Professionals, started in 2015, whose proceeds go to the NRHyA for youth scholarships and opportunities.",
  ["NRHA says the Buy a Pro Program officially started in 2015 to replace Regional Clinics as the NRHyA's primary annual fundraiser. NRHA Professionals donate two training sessions per package, which are auctioned online, and the proceeds help the NRHyA provide scholarships and opportunities for young reiners.",
   "The page says buyers do not have to be NRHA members to bid, that sessions are held at the Professional's facility, that the buyer pays travel and other costs, and that sessions must be used within a year. It also says 15% of each contract's proceeds go to the Professional's designated affiliate. Auction dates change each year; check the NRHA page."],
  ['buy'], label='What Is NRHA Buy A Pro?')

q('membership', 'what-is-the-nrha-nomination-program', 'What is the NRHA Nomination Program?',
  "Nomination makes a horse eligible to enter the NRHA Futurity and Derby. It does not enter the horse, and the nominator earns 5% of the horse's winnings in them.",
  ["NRHA's Breeder Portal says that to enter and show in the NRHA North American and European Futurity and Derby, a horse must be nominated and/or optioned into the applicable NRHA program. There is a North American program and a European program, with an option fee available so a horse can be in both. Nomination does not enter the horse; it makes it eligible to enter. Registration papers are not required at nomination.",
   "The nominator receives 5% of the Futurity and Derby winnings, even after the horse is sold. Only one member ID can be used as nominator, it does not have to be the owner's, and it cannot be changed or transferred. The page lists a January 10, 2027 deadline and says nominations can be mailed or completed online through ReinerSuite; faxed or emailed nominations are not accepted. NRHA's milestones record nearly 3,000 foals nominated in the program's first year, 2008."],
  ['nom', 'mile'], label='What Is the NRHA Nomination Program?')

q('membership', 'what-is-the-nrha-sire-and-dam-program', 'What is the NRHA Sire & Dam Program?',
  "Stallion owners donate breedings and become eligible for Futurity and Derby awards; offspring are automatically eligible with up to 50% off entry fees.",
  ["NRHA's Breeder Portal says stallion owners donate breedings and become eligible for NRHA Futurity and Derby cash awards, and mare owners buy those breedings at reduced rates. Offspring are automatically eligible for the NRHA Futurity and Derby with no nomination required. They also get up to 50% off entry fees and a later Futurity entry deadline.",
   "NRHA's Join page says the program offers breedings to top stallions through an online auction or first come, first served at a discount. The milestones page lists the Sire & Dam Program under 1966."],
  ['nom', 'join', 'mile'], label='What Is the NRHA Sire & Dam Program?')

q('membership', 'what-is-the-nrha-markel-sale', 'What is the NRHA Markel Sale?',
  "NRHA's sale of weanlings, yearlings and show horses. Horses that sell in the ring get a 50% discount on NRHA Futurity and Derby entry fees.",
  ["NRHA's Breeder Portal describes the NRHA Markel Sales as four sessions in one day: Performance Horse, Elite Yearling, Preferred Breeders and Premier. Consignors pay a $600 consignment fee plus 8% commission, and bidding is live and online.",
   "Weanlings, yearlings and show horses of Futurity or Derby age that sell in the ring receive a 50% discount on NRHA Futurity and Derby entry fees. NRHA's milestones list Peppys Superboom, bought for $240,000 in 2008, and Mr Magnum Dun It, bought for $300,000 in 2013, as the highest selling horse in NRHA/Markel Insurance Sale history at those times."],
  ['nom', 'mile'], label='What Is the NRHA Markel Sale?')

q('membership', 'what-is-the-reining-horse-foundation', 'What is the Reining Horse Foundation?',
  "The philanthropic arm of NRHA, a nonprofit set up in 2001. It runs the Dale Wilkinson Memorial Crisis Fund and scholarships, and supports the Hall of Fame.",
  ["The Reining Horse Foundation's site says it was formally established as a recognized nonprofit in 2001 and is the philanthropic arm of NRHA. It supports reiners in need through the Dale Wilkinson Memorial Crisis Fund, provides scholarships for continuing education, and perpetuates the sport's history through the NRHA Hall of Fame.",
   "NRHA's milestones list the Reining Horse Sports Foundation approved as a charitable organization in 2001, and renamed the Reining Horse Foundation in 2016. The first Rookie Day to benefit the Foundation's Crisis Fund was held in 2002."],
  ['rhf', 'mile', 'join'], label='What Is the Reining Horse Foundation?')

q('membership', 'what-is-reinersuite', 'What is ReinerSuite?',
  "ReinerSuite is NRHA's member portal. NRHA says members can see earnings records there, use the Eligibility Tool and complete nominations online.",
  ["NRHA's Join page says NRHA keeps accurate track of horse and rider earnings and makes the information available to members online in ReinerSuite. The Eligibility page directs members to log in to ReinerSuite and use the Eligibility Tool on the dashboard to check eligibility, and the Breeder Portal says nominations can be completed online through ReinerSuite."],
  ['join', 'elig', 'nom'], label='What Is ReinerSuite?')

# ---------------------------------------------------------------- EVENTS & HISTORY
q('events', 'when-was-the-first-nrha-futurity', 'When and where was the first NRHA Futurity?',
  "In 1966 in Columbus, Ohio: 24 entries, $10,500 paid out and $2,400 to winner Dale Wilkinson on Pocorochie Bo. It moved to Oklahoma City in 1986.",
  ["NRHA's milestones page lists the first NRHA Futurity in 1966 in Columbus, Ohio, with 24 entries paying out $10,500 and $2,400 going to the winner, Dale Wilkinson and Pocorochie Bo.",
   "The same page lists a 1972 Futurity in Sedalia, Missouri, and the move of the Futurity from Columbus to Oklahoma City in 1986. The Futurity marked its 40th anniversary in 2005."],
  ['mile'], label='When Was the First NRHA Futurity?')

q('events', 'how-has-the-nrha-futurity-purse-grown', 'How big has the NRHA Futurity purse become?',
  "NRHA's milestones track the Open winner's check from $2,400 in 1966 to $350,000 in 2021, and a 2024 Open purse of $2.26 million across Levels 4 to 1.",
  ["NRHA's milestones page records: a first $100,000 Futurity winner in 1983 (Craig Johnson on Lucky Bay Glo); the first $150,000 winner in 2000 (Todd Sommers on Von Reminic); the Open champion guaranteed $175,000 in 2003, with Duane Latimer on The Great Whiz taking the first $175,000 check; a $250,000 Open Level 4 champion in 2020 thanks to Futurity Challenge donors; and in 2021 the first Level 4 Open championship to pay $350,000, won by Ten Thirty and Casey L. Deary.",
   "In 2024 the page lists a record Open Futurity purse across Levels 4 to 1 of $2.26 million, with more than $3 million paid across open and non pro for the first time. NRHA's Join page says the winner of the Futurity Open Level 4 class receives over $350,000."],
  ['mile', 'join'], label='How Big Is the NRHA Futurity Purse?')

q('events', 'when-did-the-nrha-derby-start', 'When did the NRHA Derby start?',
  "NRHA's milestones list the first NRHA Maturity (Derby) in 1980 in Raleigh, North Carolina, with later moves to St. Paul in 1985 and Oklahoma City in 1994.",
  ["The milestones page lists the first NRHA Maturity (Derby) held in 1980 in Raleigh, North Carolina. It records the Derby moving to St. Paul, Minnesota in 1985 and to Oklahoma City in 1994.",
   "Derby purses grew: the milestones record the Derby breaking the $600,000 purse mark in 2008, a record $1.6 million payout in 2024 and a record $1.7 million in total prize money in 2025."],
  ['mile'], label='When Did the NRHA Derby Start?')

q('events', 'who-has-won-the-futurity-derby-and-nrbc', 'Which horses have won the Futurity, Derby and NRBC?',
  "NRHA's milestones name Spooks Gotta Whiz, Not Ruf At All and A Vintage Smoke among horses that won all three major North American events.",
  ["From the milestones page: Spooks Gotta Whiz won the NRHA Futurity Open Championship in 2010 with Jordan Larson and then the Level 4 Open at the National Reining Breeders Classic and the NRHA Derby with Shawn Flarida in 2012, and is described as the first stallion to win all three of NRHA's major North American events.",
   "Not Ruf At All and Jason Vanlandingham completed a trifecta of major event Level 4 Open wins with the 2013 NRHA Futurity, 2014 NRHA Derby and the NRBC. In 2020, A Vintage Smoke and Vanlandingham were crowned champion of all three major North American events. In 2008, Wimpys Little Chic and Shawn Flarida were the first horse and rider combination to win the NRHA Open Futurity, NRBC Open and NRHA Open Derby consecutively.",
   "RR Star was the first horse to win both the NRHA Futurity and the NRHA Derby, per the 2003 entry."],
  ['mile'], label='Futurity, Derby and NRBC Winners')

q('events', 'who-were-the-first-women-and-first-international-winners', 'Who were the first women and international riders to win major NRHA events?',
  "Per NRHA's milestones: Andrea Fappani was the first international Open Futurity winner (2001), Kelly Zweifel the first woman to win the Derby (2006).",
  ["NRHA's milestones page lists: in 2001, Andrea Fappani became the first international rider to win the NRHA Open Futurity, and RR Star became the first APHA horse to win it; in 2006, Kelly Zweifel of Italy, riding Master Snapper, became the first woman to win one of NRHA's major events, the NRHA Derby; in 2012, Ann Fonck, a Belgian rider based in Italy, became the first woman to win the NRHA European Derby Open; and in 2024, Kaci O'Rourke aboard The Firemen became the first woman to win the Level 4 NRHA Open Futurity.",
   "Also listed: Beth Himes served as NRHA's first woman President in 2012."],
  ['mile'], label='First Women and International Winners')

q('events', 'what-are-the-nrha-european-futurity-and-derby', 'When did NRHA start the European Futurity and Derby?',
  "NRHA's milestones list the first NRHA European Futurity and Show in 2009 in Kreuth, Germany, and the first European Derby in 2011 in Manerbio, Italy.",
  ["The milestones page records the first NRHA European Futurity and Show in 2009 in Kreuth, Germany, and the first NRHA European Derby and Pre Futurity in 2011 in Manerbio, Italy.",
   "It also lists the NRHA European Futurity in 2024 as the first event in Europe to have $1 million in added money."],
  ['mile'], label='When Did the European Futurity Start?')

q('events', 'who-won-reining-medals-at-the-world-equestrian-games', 'Who won reining medals at the World Equestrian Games?',
  "NRHA's milestones list team gold for the USA in 2002, 2006 and 2010, and individual gold for Shawn Flarida, Duane Latimer and Tom McCutcheon.",
  ["From NRHA's milestones page. 2002 (Jerez, Spain, first WEG with reining): team gold US, silver Canada, bronze Italy; individual gold Shawn Flarida (US), silver Tom McCutcheon (US), bronze Shawna Sapergia (Canada). 2006 (Aachen, Germany): team gold US, silver Canada, bronze Italy; individual gold Duane Latimer (Canada) after a run-off, silver Tim McQuay (USA), bronze Aaron Ralston (USA).",
   "2010 (Lexington, Kentucky): team gold USA, silver Belgium, bronze Italy; individual gold Tom McCutcheon on Gunners Special Nite, silver Craig Schmersal on Mister Montana Nic, bronze Duane Latimer on Dun Playin Tag. The page also lists the first FEI Reining World Championship in 2008 in Manerbio, Italy."],
  ['mile'], label='Reining at the World Equestrian Games')

q('events', 'when-was-the-nrha-hall-of-fame-founded', 'When was the NRHA Hall of Fame established?',
  "NRHA's milestones list the Hall of Fame as established in 1986. Eleuterio Arcese became its first European member inducted in 2004.",
  ["The milestones page lists 1986 as the year NRHA established its Hall of Fame, and 2004 as the year Eleuterio Arcese became the first European member inducted. It lists the inaugural NRHA Dale Wilkinson Lifetime Achievement Award as presented to Sally Brown in 2007.",
   "For the complete roster, see NRHA's Hall of Fame page."],
  ['mile', 'hof'], label='When Was the NRHA Hall of Fame Founded?')

# ---------------------------------------------------------------- RECORDS
_riders = MDE['Million Dollar Riders']
_n = {k: len(v) for k, v in MDE.items()}
assert (_n['Million Dollar Riders'], _n['Million Dollar Owners'], _n['Million Dollar Dams'], _n['Million Dollar Sires']) == (59, 38, 18, 66)

q('records', 'who-was-the-first-million-dollar-rider', 'Who was the first NRHA Million Dollar Rider?',
  "Bill Horn, in 1995. NRHA's Million-Dollar Earners page lists 59 riders at the $1 million level, with Mandy McCutcheon the first woman and Non Pro in 2007.",
  ["NRHA's Million-Dollar Earners page says Hall of Fame inductee Bill Horn, one of the sport's founding members and leading riders, became the first person to win over $1,000,000 in NRHA competition in 1995. The milestones page lists him as named the first Million Dollar Rider at the NRHA Futurity in Oklahoma City.",
   "The page's $1 million rider table lists 59 riders in all, with Tim McQuay second in 1997. The milestones page says Mandy McCutcheon became the first non pro and first woman to reach Million Dollar Rider status in 2007, NRHA's tenth, and Rudi Kronsteiner the first European-based Million Dollar Rider in 2011."],
  ['mde', 'mile'], label='Who Was the First Million Dollar Rider?')

q('records', 'who-is-nrhas-leading-rider', "Who is NRHA's leading rider by earnings?",
  "Andrea Fappani is the only rider on NRHA's Million-Dollar Earners page at the $10 million level, listed in 2025. Shawn Flarida is at $8 million.",
  ["The Million-Dollar Earners page lists one rider in its Ten Million Dollar Riders table: Andrea Fappani, in 2025. It lists him at nine million in 2024, eight million in 2023, seven million in 2021, six million in 2020, five million in 2017, four million in 2015, three million in 2012, two million in 2010 and one million in 2006.",
   "Shawn Flarida is listed at eight million in 2026. Casey Deary is listed at six million in 2025, and Jason Vanlandingham, Craig Schmersal and Casey Deary appear at five million. The milestones page says Fappani became NRHA's All Time Leading Rider in 2021, when he became the first member to pass $7 million in lifetime earnings."],
  ['mde', 'mile'], label="Who Is NRHA's Leading Rider?")

q('records', 'who-was-the-first-million-dollar-sire', 'Who was the first NRHA Million Dollar Sire?',
  "Hollywood Jac 86. NRHA's earners page lists him in 1993 and its milestones page lists 1994, so the two pages disagree by a year.",
  ["The Million-Dollar Earners page says Hollywood Jac 86, a leading NRHA sire for many years, was the first sire to accumulate over $1,000,000 in offspring earnings, in 1993. NRHA's Historic Milestones page lists him as named NRHA's first Million Dollar Sire in 1994.",
   f"The Million Dollar Sires table lists {_n['Million Dollar Sires']} sires in all. Hollywood Dun It, a son of Hollywood Jac 86, is listed at $1 million in 1997, $2 million in 2000 and $5 million in 2007."],
  ['mde', 'mile'], label='Who Was the First Million Dollar Sire?')

q('records', 'which-sire-has-the-highest-earnings-level', 'Which NRHA sire has the highest earnings level?',
  "Gunnatrashya, listed at $18 million in 2026 on NRHA's Million-Dollar Earners page, ahead of his sire Gunner and Spooks Gotta Whiz at $16 million.",
  ["The Million-Dollar Earners page lists one sire in its Eighteen Million Dollar Sires table, Gunnatrashya (by Gunner out of Natrasha), in 2026; he is also the only sire in the Seventeen Million table. Gunner (by Colonelfourfreckle out of Katie Gun) and Spooks Gotta Whiz (by Spooks Gotta Gun out of Prettywhizprettydoes) are both listed at sixteen million in 2026.",
   "Magnum Chic Dream is listed at fifteen million in 2026, and Wimpys Little Step at fourteen million in 2026. Topsail Whiz is listed at twelve million in 2018 and thirteen million in 2024. The milestones page says Topsail Whiz was the first to $12 million as a sire, and that Gunner became the first $15 million sire in 2024."],
  ['mde', 'mile'], label='Which Sire Has the Highest Earnings?')

q('records', 'who-was-the-first-million-dollar-dam', 'Who was the first NRHA Million Dollar Dam?',
  "Ebony Shines, in 2018. NRHA's earners page lists 18 Million Dollar Dams, and Wimpys Little Chic as the only $2 million dam, in 2024.",
  ["NRHA's milestones page lists Ebony Shines as the first Million Dollar Dam in 2018, and the Million Dollar Dams table starts with her (by Shining Spark out of Ebony Whiz). The table lists 18 dams in all.",
   "The Two Million Dollar Dams table lists one dam, Wimpys Little Chic (by Wimpys Little Step out of Collena Chic Olena), in 2024. The milestones page says she became the first $2 Million Dam in 2023, so the pages differ by a year."],
  ['mde', 'mile'], label='Who Was the First Million Dollar Dam?')

q('records', 'who-was-the-first-million-dollar-owner', 'Who was the first NRHA Million Dollar Owner?',
  "Lance Griffin, per NRHA's milestones, in 2007. Arcese Quarter Horses USA was the first Two Million Dollar Owner (2013) and first at $3 million (2024).",
  ["NRHA's milestones page says Lance Griffin became the first Million Dollar Owner in 2007. The owner table lists Lance Griffin and Tim McQuay in 2007, and 38 owners in all at the $1 million level.",
   "Arcese Quarter Horses USA is listed as the first Two Million Dollar Owner in 2013 on both pages. The Three Million Dollar Owners table lists Arcese Quarter Horses, USA in 2023, Corinna Schumacher in 2024 and Vaughn Zimmerman in 2025, while the milestones page lists Arcese as the first $3 Million Owner in 2024."],
  ['mde', 'mile'], label='Who Was the First Million Dollar Owner?')

q('records', 'which-horse-has-earned-the-most-in-nrha-history', 'Which horse is the leading NRHA money earner?',
  "Per NRHA's milestones, Down Right Amazing, who became the first horse to cross $1 million in total earnings in 2025 with Casey Deary.",
  ["NRHA's milestones page lists, for 2024, Down Right Amazing as the highest-earning horse in NRHA history, and for 2025, Down Right Amazing, ridden by Casey Deary, as the first horse in NRHA history to cross $1 million in total earnings.",
   "Earlier milestones: in 2003 RR Star and Custom Pistol became the first horses to earn over $200,000, in 2009 Wimpys Little Chic became the first to break $400,000, and in 2010 Wimpys Little Chic became the first to exceed $500,000, ridden by Shawn Flarida and owned by Arcese Quarter Horses USA."],
  ['mile'], label='Which Horse Has Earned the Most?')

q('records', 'how-did-the-million-dollar-earners-program-begin', 'How did the Million-Dollar Earners program begin?',
  "NRHA says the first million-dollar sire (1993) and first million-dollar rider (1995) prompted the association to start a program recognizing such milestones.",
  ["NRHA's Million-Dollar Earners page says that Hollywood Jac 86 becoming the first sire past $1,000,000 in offspring earnings and Bill Horn becoming the first person to win over $1,000,000 in NRHA competition were astounding milestones that prompted the association to institute a program to recognize individuals who achieve this level.",
   "The page says NRHA has recognized more than 100 million-dollar milestones and countless multimillion achievements. It tracks riders, owners, sires and dams."],
  ['mde'], label='How Did Million-Dollar Earners Begin?')

# ---------------------------------------------------------------- YOUTH
q('youth', 'how-old-must-a-youth-be-to-join-nrha-youth', 'Who can join the NRHA Youth program?',
  "Anyone 18 or younger as of January 1, with a birthdate on file at the NRHA office before showing. A Youth Non Pro card is needed for Non Pro classes.",
  ["The Youth Show Rules say any youth eighteen or younger as of January 1 may become a member of the NRHA Youth Program, and the birthdate must be on file with the NRHA office before showing. Youth membership allows showing in any NRHA class the youth is eligible for. To show in an NRHA Non Pro class, the youth must obtain a Youth Non Pro card.",
   "Youth may not show in Rookie Professional. NRHA's milestones record that youth classes were added to NRHA competition in 1986 and that the National Reining Horse Youth Association was formed in 2001."],
  ['hb', 'mile'], label='Who Can Join NRHA Youth?')

q('youth', 'what-are-the-nrha-youth-classes', 'What youth classes does NRHA offer?',
  "Youth 10 & Under Short Stirrup, Youth 13 & Under, Youth 14-18, Youth Rookie 18 & Under and Unrestricted Youth, all by age as of January 1.",
  ["The Show Rules list Category 3 youth classes: Youth 10 & Under Short Stirrup; Youth 13 & Under; Youth 14-18; Youth Rookie 18 & Under; and Unrestricted Youth. Ages are counted as of January 1 of the current year. Youth 13 & Under and Youth 14-18 are Top Ten classes and require horses with ownership as defined in the Youth rules.",
   "Short Stirrup, Youth Rookie and Unrestricted Youth let riders use a horse without those ownership restrictions and are not Top Ten classes. In aged events, a Youth Non Pro class is for youth 18 and younger, and 13 & under and 14-18 can also be approved if requested."],
  ['show'], label='What Youth Classes Does NRHA Offer?')

q('youth', 'what-is-the-short-stirrup-class', 'What is the Youth 10 & Under Short Stirrup class?',
  "A class for riders 10 and under that must use Pattern A or B. Holding the saddle is not penalized, and riders may use one or two hands and closed reins.",
  ["The Show Rules describe Youth 10 & Under Short Stirrup as a class for youth 10 and under as of January 1 that must run Pattern A or B only. Riders may use a horse without the ownership restrictions in the Youth rules. It is not a Top Ten class and its points do not count toward Rookie or Youth Rookie eligibility.",
   "There is no penalty for holding the saddle, riders may use standard reins or any type of closed reins, and may ride with one or two hands on the reins at any time. NRHA's milestones list the class as debuting in 2007."],
  ['show', 'mile'], label='What Is the Short Stirrup Class?')

q('youth', 'what-are-the-youth-horse-ownership-and-lease-rules', 'Who must own a horse shown in NRHA youth classes?',
  "In Youth 13 & Under and 14-18, the horse must be owned solely by the youth, immediate family, or a business owned only by them. Leases are allowed in set cases.",
  ["The Youth Show Rules say horses shown in Youth 13 & Under and Youth 14-18 classes must be solely and completely owned by the youth, a member of the youth's immediate family, or a business entity whose only owners are the youth or immediate family. Ownership is shown by the competition license.",
   "A leased horse may be shown in youth competition if the youth submits a lease application and fees before competing. The lease must be to an individual, all leases end on December 31, and the lessee may show the horse in all categories except Categories 2 and 6. Only one lease at a time per horse is recognized, and the lessor may not show the horse during the lease.",
   "No stallions, monorchid or cryptorchid horses are permitted in any Category 3 youth classes."],
  ['hb'], label='Youth Horse Ownership and Lease Rules')

q('youth', 'what-fees-apply-to-nrha-youth-classes', 'What fees apply to NRHA youth classes?',
  "Youth reinings held with a regular NRHA show have no approval fee, and NRHA youth reinings carry no judges' or office fee. A stand-alone youth reining is $20.",
  ["The Youth Show Rules say there is no show approval fee for youth reinings held in conjunction with a regular NRHA approved reining, and a $20 approval fee for anyone hosting only a youth reining. There is no judges' fee or office fee in any NRHA youth reining.",
   "When calculating youth money, the NRHA plaque cost cannot be deducted and the NRHA 5% fee is not deducted or paid. Prize money for added money and jackpot youth classes uses NRHA Payback Schedule A. Neither a no score nor a zero earns youth points."],
  ['hb'], label='Fees in NRHA Youth Classes')

q('youth', 'what-is-the-entry-level-program', 'What is the NRHA Entry Level program?',
  "An associate-membership ladder of beginner classes. Horses need no ownership requirement and no NRHA competition license.",
  ["NRHA describes the Entry Level Program as a fun, educational, family-oriented ladder of competition with an inexpensive associate membership. Each rung lets beginning reiners compete with others of the same skill level, and an awards program recognizes achievements. NRHA says Entry Level classes do not require ownership or an NRHA competition license for the horse.",
   "Category 10 lists the classes: Entry Level Ride & Slide at Level 1 and Level 2 in Open, Non Pro and Youth, plus Green Reiner Level 1 and Level 2. NRHA's milestones list Entry Level Programs debuting in 2010, and the Join page says there are 150 Entry Level events a year."],
  ['entry', 'show', 'mile', 'join'], label='What Is the NRHA Entry Level Program?')

q('youth', 'what-are-the-ride-and-slide-show-rules', 'What are the Entry Level Ride & Slide show conditions?',
  "Ride & Slide shows are jackpot shows with up to $100 added per class, entry fees capped at $20 if jackpotted, and relaxed patterns with simple lead changes.",
  ["The Show Rules say Entry Level Ride & Slide Level 1 or 2 shows must be jackpotted and can be jackpot only or have up to $100 in added money for each class. Entry fees can be no more than 10% of the added money, or $20 if jackpotted, and youth classes can have no more than a $10 entry fee. Show management pays a $30 application fee and does not remit the 5% NRHA retainage fee.",
   "Horses do not need an NRHA competition license. Shows may use relaxed patterns, submitted with the approval form, that include at least two sliding stops, two circles in each direction, four spins to the left and four spins to the right, and simple lead changes are allowed."],
  ['show'], label='Ride & Slide Show Conditions')

q('youth', 'what-is-green-reiner', 'What is NRHA Green Reiner?',
  "Green Reiner Level 1 and 2 are Category 10 entry-level classes, run in jackpot-only Green shows using NRHA patterns 1 to 18 with simple lead changes allowed.",
  ["The Show Rules list Green Reiner Level 1 and Level 2 under Category 10. Green Level shows must be held in conjunction with an NRHA Ancillary show, can be jackpot only, cannot charge a judge's fee, and limit entry fees to $30. They must use NRHA patterns 1 to 18, with simple lead changes allowed, and horses do not need a competition license.",
   "Green Reiner points follow the NRHA Green Point Scale: with 20 horses competing, first place receives 20 points, second 19, third 18, and so on. Neither a no score nor a zero earns points. NRHA's milestones list the first Green Reiner 1 buckle winner announced in 2010."],
  ['show', 'mile'], label='What Is NRHA Green Reiner?')

q('youth', 'what-is-para-reining', 'What is Para-Reining?',
  "Para-Reining lets riders with physical or mental disabilities show reining horses safely, using rider allowances. Para-Reining classes may not have added money.",
  ["The Show Rules say Para-Reining is open to riders with physical or mental disabilities to provide the opportunity to safely and effectively show reining horses. Para-Reining classes may not have added money, all riders must be NRHA members and submit an NRHA Para-Reining Physician's Statement before showing, and horses do not need a competition license.",
   "Shows may use NRHA patterns or relaxed patterns with at least one sliding stop, one circle in each direction and a minimum of two spins each way, and every exhibitor in a class runs the same modified pattern. Youth Patterns A and B are also for Para-Reining.",
   "The Rules for Judging allow Para-Reining riders to pick circle size and speed when the pattern does not specify, hold the saddle, use closed reins, ride with one or two hands, and use listed provisions such as specialty braces, audio communication equipment, a trainer in the arena, and whips. NRHA's milestones list an Adaptive Reining class debuting in 2014, now called Para-Reining."],
  ['show', 'rfj', 'mile'], label='What Is Para-Reining?')
