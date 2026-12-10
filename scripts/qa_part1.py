"""Sport, scoring and penalty questions. Facts: 2026 NRHA Handbook, NRHA milestones and About pages."""
from qa_core import q

# ---------------------------------------------------------------- THE SPORT
q('sport', 'what-is-reining', 'What is reining?',
  "Reining is a judged event where a ranch-type horse shows its athletic ability in the arena by running a set NRHA pattern of circles, spins, rollbacks and stops.",
  ["NRHA describes reining as a judged event designed to show the athletic ability of a ranch type horse within the confines of a show arena.",
   "In NRHA competition, contestants run a pre-selected, approved pattern from the NRHA Handbook. NRHA lists what each pattern includes: small slow circles, large fast circles, flying lead changes, roll backs, 360-degree spins done in place, and sliding stops, which it calls the hallmark of the reining horse."],
  ['about'], label='What Is Reining?')

q('sport', 'where-reining-came-from', 'Where did reining come from?',
  "NRHA's Handbook says reining maneuvers originated from moves a cow horse must use in its work, and that they have been refined to today's level of competition.",
  ["The Freestyle Reining section of the NRHA Handbook states that reining maneuvers originated from moves that a cow horse must use in performing its duties, and have been refined to the high level of competition that exists today.",
   "NRHA's stated purpose reflects that ranch background: it includes promoting public interest in agriculture and ranching through reining horse shows and programs."],
  ['free', 'about'], label='Where Did Reining Come From?')

q('sport', 'what-is-nrha', 'What is the National Reining Horse Association (NRHA)?',
  "NRHA is a nonprofit founded in 1966 that sets the standard for reining worldwide. It writes the Handbook, approves judges and shows, and tracks earnings.",
  ["NRHA describes itself as a nonprofit organization dedicated to promoting the reining horse, and as the standard setting body for the sport of reining worldwide.",
   "Its stated mission is to promote the reining horse worldwide and advance the finest traditions of western horsemanship. Its purposes include developing standards of performance and judging, encouraging the development and breeding of better reining horses, and disseminating information about reining horses.",
   "NRHA also keeps horse and rider earnings records. Members can see them online in ReinerSuite."],
  ['about', 'join'], label='What Is the NRHA?')

q('sport', 'when-was-nrha-founded', 'When was NRHA founded?',
  "NRHA was formed in 1966 and incorporated on November 30, 1966. Its first NRHA Futurity was held the same year in Columbus, Ohio.",
  ["NRHA's milestones page lists 1966 as the year of the association's formation, and records that it was incorporated on November 30, 1966.",
   "The same page lists the first NRHA Futurity in 1966 in Columbus, Ohio. It had 24 entries and paid out $10,500, with $2,400 going to the winner, Dale Wilkinson on Pocorochie Bo."],
  ['mile', 'about'], label='When Was NRHA Founded?')

q('sport', 'how-big-is-nrha', 'How big is NRHA?',
  "NRHA's About page lists 370+ premier events, $30 million awarded, 40 countries reached and 15,000 members. Its Join page adds 150 Entry Level events a year.",
  ["NRHA's About page shows four headline numbers: 370+ premier events, $30M in money awarded, 40 countries reached and 15K members.",
   "The Join page says members can take part in more than 370 NRHA-approved events a year, plus 150 Entry Level events. It says those shows pay out nearly $30 million, and that the top prize is over $350,000 for the winner of the NRHA Futurity Open Level 4 class.",
   "These are NRHA's own rounded figures as published on those pages, read December 10, 2026."],
  ['about', 'join'], label='How Big Is NRHA?')

q('sport', 'is-reining-olympic', 'Is reining an Olympic sport?',
  "NRHA's milestones list reining's recognition by the FEI in 2000 and its approval for the World Equestrian Games in 2002. They do not mention the Olympic Games.",
  ["NRHA's milestones page records these steps toward international competition: in 1998 reining was accepted as the first western discipline of the United States Equestrian Team; in 2000 it was accepted by the Federation Equestre International (FEI) for international competition; and in 2002 it was approved for the World Equestrian Games in Jerez, Spain.",
   "The page also lists medalists at the 2002, 2006 and 2010 World Equestrian Games and the first FEI Reining World Championship in 2008. The word Olympic does not appear on that page, so this site makes no claim either way about the Olympic Games."],
  ['mile'], label='Is Reining an Olympic Sport?')

q('sport', 'where-is-nrha-headquartered', 'Where is NRHA headquartered?',
  "NRHA is based in Oklahoma City at 3021 W. Reno Ave. Its milestones say the office moved to Oklahoma City in 1998 and into the Reno Avenue building in 2015.",
  ["NRHA's website gives its address as 3021 W. Reno Ave., Oklahoma City, OK 73107, with the phone number 405-946-7400.",
   "The milestones page lists two moves: in 1998 the NRHA office relocated to Oklahoma City, and in 2015 NRHA, the Reining Horse Foundation and the NRHA Hall of Fame moved into the new headquarters at 3021 West Reno."],
  ['mile', 'about'], label='Where Is NRHA Headquartered?')

q('sport', 'when-was-reiner-magazine-first-published', 'When was the NRHA Reiner magazine first published?',
  "NRHA's milestones list the first REINER magazine in 1980. Members can choose a printed NRHA Reiner subscription; Life members get the digital edition free.",
  ["The milestones page lists 1980 as the year the first REINER magazine was published.",
   "Under the Handbook's membership rules, members may elect to receive the printed NRHA Reiner, one subscription per address. Life members have full NRHA rights but not a print subscription, which they can buy at member rates or skip in favor of the free digital edition at nrha.com."],
  ['mile', 'show'], label='When Did NRHA Reiner Start?')

q('sport', 'what-is-freestyle-reining', 'What is freestyle reining?',
  "Freestyle reining is a musical reining class. Riders must show four spins each way, three stops and a lead change each direction, within four minutes.",
  ["The Handbook's Freestyle Reining rules call for riders to use the reining maneuvers creatively and to expand them to music through choreography. Required maneuvers are a minimum of four consecutive spins to the right, four consecutive spins to the left, three stops, and one lead change at the lope in each direction.",
   "Riders may use two hands, one hand or no hands, and any bit approved by the Handbook. The time limit is a maximum of four minutes, beginning when the music starts. Failing to perform all required maneuvers, or to finish within the time limit, scores a zero.",
   "Costumes and props are permitted but not required, and props may never hinder the judges' view of the horse. NRHA's milestones record the first Freestyle Reining in 1986 at the NRHA Derby in St. Paul, Minnesota."],
  ['free', 'mile'], label='What Is Freestyle Reining?')

q('sport', 'does-nrha-have-an-animal-welfare-policy', 'Does NRHA have an animal welfare and medications policy?',
  "Yes. NRHA's Board approved an Animal Welfare and Medications rule in July 2011, and horses in NRHA approved classes are subject to medication testing.",
  ["NRHA's welfare page says the Board of Directors voted in July 2011 to approve an Animal Welfare and Medications rule with a multi-phase testing and research policy. The milestones page also lists the Animal Welfare & Medications Policy as approved in July 2011.",
   "The page states that NRHA does not accept any form of abuse or mistreatment of horses and does not condone the use of drugs, chemicals or foreign substances to alter performance.",
   "The Handbook says all NRHA members must comply with the medications rules, and that all horses competing in NRHA approved classes, except exhibition and para-reining classes, are subject to medications testing. Full details are in the current Animal Welfare and Medications Policy at nrha.com/welfare."],
  ['welf', 'gen', 'mile'], label='NRHA Welfare and Medications Policy')

# ---------------------------------------------------------------- SCORING
q('scoring', 'how-is-reining-scored', 'How is a reining run scored?',
  "Each run starts at 70. Judges add or subtract up to 1½ points per maneuver group in half-point steps, then deduct penalties. Scores follow each horse.",
  ["The Judges' Guide explains that scoring is on a positive numeric scale with 70 denoting an average performance. Patterns are made of seven or eight maneuver groups, and the judge scores each group from -1½ for extremely poor quality to +1½ for excellent quality, in half-point steps. A score of 0 means the maneuver was correct with no degree of difficulty.",
   "The maneuver scores are added to the starting 70 to give a gross score, any penalties are deducted, and the final score is announced after each horse works.",
   "The Rules for Judging describe the scale as running from zero to infinity."],
  ['jg', 'rfj'], label='How Is a Reining Run Scored?')

q('scoring', 'what-does-a-70-mean-in-reining', 'What does a score of 70 mean in reining?',
  "In NRHA scoring, 70 is an average performance and the starting point for every run. Quality earns credit above 70; faults and penalties pull it down.",
  ["The Rules for Judging say the scoring runs from zero to infinity with seventy (70) denoting an average performance. The Judges' Guide adds that the total of the maneuver scores is combined with the starting score of 70, and penalties are deducted from that gross score to calculate the final score.",
   "A maneuver that is correct with no degree of difficulty is scored 0, which leaves it at the 70 baseline. Better quality earns plus points, up to +1½ per maneuver group, and poorer quality earns minus points, down to -1½."],
  ['rfj', 'jg'], label='What Does a Score of 70 Mean?')

q('scoring', 'what-is-a-maneuver-score', 'What is a maneuver score in reining?',
  "A maneuver score is the mark a judge gives each maneuver group, from -1½ to +1½ in half-point steps. Zero means correct with no degree of difficulty.",
  ["NRHA patterns are divided into seven or eight maneuver groups, and judges evaluate each one individually on how it was executed against the pattern description, the rules for judging and the quality standard in the Handbook.",
   "Each group gets a mark from -1½ (extremely poor quality) to +1½ (excellent quality) in half-point increments. The marks are totaled, added to 70, and penalties are then subtracted."],
  ['jg'], label='What Is a Maneuver Score?')

q('scoring', 'what-do-reining-judges-reward', 'What do reining judges look for?',
  "NRHA's standard is a horse guided with little or no apparent resistance. After faults, credit goes to smoothness, finesse, attitude, quickness and authority.",
  ["The Handbook's standard for judging says that to rein a horse is not only to guide him but to control his every movement. The best reined horse is willingly guided with little or no apparent resistance and is dictated to completely. Any movement on his own is a lack of control.",
   "Every deviation from the written pattern is considered a lack of, or temporary loss of, control, and is marked down according to severity. After faults are deducted, credit is given for smoothness, finesse, attitude, quickness and authority in performing the maneuvers, using controlled speed that raises the difficulty and makes the horse more exciting to watch.",
   "The Judges' Guide reprints this standard in full and calls it NRHA's strongest tool for consistent evaluations."],
  ['jg'], label='What Do Reining Judges Look For?')

q('scoring', 'when-did-nrha-start-scoring-maneuvers', 'When did NRHA start scoring individual maneuvers?',
  "NRHA's milestones list 1985 as the year it initiated the new Judging System, which scored maneuvers rather than assessing the overall run.",
  ["The milestones page says that in 1985 NRHA initiated the new Judging System, which began the scoring of maneuvers rather than the assessment of the overall run.",
   "NRHA's About page calls the NRHA Judging System the leading format for judging an equine event that combines technical and stylistic elements with consideration of degree of difficulty, and says many segments of equine judging have embraced it."],
  ['mile', 'about'], label='When Did Maneuver Scoring Start?')

q('scoring', 'how-are-ties-for-first-place-decided', 'How are ties for first place decided in reining?',
  "Tied riders can agree to a run-off or to be co-champions. If they disagree, the rider who refuses to run off forfeits first place to the other.",
  ["Under the Rules for Judging, a tie for first is worked off if the tied exhibitors agree to a run-off. They may instead agree not to run off and be named co-champions, but they must settle who gets the awards by a mutually agreed tie-breaker such as a coin flip. If they do not agree, the exhibitor who does not want to run off forfeits first place to the other.",
   "Riders in a run-off must be at the gate with their horses within a maximum of ten minutes after the last horse in the class exits the pen. If a tie remains after the run-off, the entrants are co-champions and split the prize money from their placings evenly.",
   "Exceptions: Freestyle Reining has its own tie rules, and Category 2 Snaffle Bit or Hackamore classes do not require a run-off for first place."],
  ['rfj'], label='How Are Ties for First Decided?')

q('scoring', 'what-happens-when-a-horse-stumbles', 'How are stumbles judged in reining?',
  "A stumble is not a penalty, but a severe one that significantly detracts from a maneuver costs that maneuver ½ point in the judge's score.",
  ["The Judges' Guide treats a stumble as a non-penalty consideration. If it is severe enough to significantly detract from the quality of the maneuver, NRHA requires the judge to reduce that maneuver's score by ½ point. Its example: very good circles worth a plus one would become plus ½.",
   "The Rules for Judging say the same: a horse that severely stumbles, significantly detracting from the maneuver, has the maneuver reduced by one half point."],
  ['jg', 'rfj'], label='How Are Stumbles Judged?')

q('scoring', 'can-judges-confer-on-a-score', 'Can judges confer before scoring a run?',
  "No. Judges may not confer on a penalty or maneuver score before submitting it. If a major penalty is unclear, the score is held for a conference or video.",
  ["The Rules for Judging say judges may not confer on any penalty or maneuver score before submitting a score. If a major penalty (one that results in a no score, a zero, a two-point penalty or a five-point penalty) is unclear, the judge submits a score and asks that it be held pending a conference or a review of the official video.",
   "If the judges decide a penalty was incurred, it is applied. If not, the score is announced as submitted. No judge is required to change a score after a conference or replay, and each judge's call is individual.",
   "Video may be used only if the judge believes all entries have been videotaped."],
  ['rfj', 'jg'], label='Can Judges Confer on a Score?')

q('scoring', 'can-you-request-a-review-of-a-penalty', 'Can an exhibitor ask for a review of a major penalty?',
  "Yes. An exhibitor or owner may request review of a zero, 2-point or 5-point penalty within 30 minutes of the last run, via the steward. The judge may deny it.",
  ["Under the Rules for Judging, an exhibitor or owner in the class may request a review of a major penalty: a penalty score of zero, a two-point penalty or a five-point penalty. The judges may deny or honor the request, and to honor it they must believe the entire class was videotaped by an official videographer.",
   "The request must be made no later than thirty minutes after the last run of the day and before the judges leave the grounds. Exhibitors and owners may not contact the judges directly during the process. The request goes to the Show Steward, Show Representative or, if needed, show management, who take it to the judges."],
  ['rfj'], label='Can You Ask for a Penalty Review?')

q('scoring', 'what-is-a-re-ride', 'What is a re-ride in reining?',
  "A re-ride is a second run a judge may award when an unavoidable circumstance disrupts a horse and rider's pattern. The score is held until the rider decides.",
  ["NRHA permits the judge the option of awarding a re-ride if an unavoidable circumstance disrupts a horse and rider's pattern. The judge should tell the NRHA Representative, Steward or show management as soon as possible.",
   "If the horse was able to complete the pattern but a re-ride is warranted, the score is held until the rider decides whether to take the re-ride."],
  ['rfj'], label='What Is a Re-Ride in Reining?')

q('scoring', 'are-reining-judges-decisions-final', "Are a reining judge's decisions final?",
  "Yes. The Handbook states that all judges' decisions are final, and that judges alone decide whether a rider completed the pattern as written.",
  ["The Patterns section and the Show Rules both state that all judges' decisions are final. The Rules for Judging add that judges are the sole persons responsible for determining whether a rider has correctly completed the pattern as written.",
   "The review process for major penalties is the one route the Handbook provides for asking judges to look again, and the judges may deny the request."],
  ['pat', 'show', 'rfj'], label="Are a Judge's Decisions Final?")

q('scoring', 'how-do-you-become-an-nrha-judge', 'How do you become an NRHA judge?',
  "Applicants must be 21, an NRHA member in good standing for 24 months, pass an Applicant Seminar and Judges School tests, and be re-tested every two years.",
  ["The Handbook says NRHA judge approval is a privilege, not a right, granted by the Board of Directors. A prospective judge must attend an NRHA Applicant Seminar and pass its testing, which makes them eligible for an NRHA Judges School. After passing the school's testing, their names are submitted for consideration for judging privileges.",
   "The applicant must be at least twenty-one years old and must have been an NRHA General, Non Pro or Professionals member in good standing for 24 months before applying. Approved judges must stay current NRHA members and be re-tested every two years, and the Judges Committee can require any judge to attend school and re-test or face immediate suspension of privileges."],
  ['judges'], label='How Do You Become an NRHA Judge?')

q('scoring', 'what-is-jeep-nrha-judges-evaluation-program', 'What is JEEP, the NRHA judges evaluation program?',
  "JEEP is the Judges Evaluation and Education Program. Reviews through it are non-punitive, are used to educate judges, and depend on official show video.",
  ["The Handbook says performance reviews of judges may be requested through the Judges Evaluation and Education Program (JEEP). All reviews through JEEP are non punitive and are used for the education and improvement of NRHA judges.",
   "Reviews depend on the availability of official show video, non-approved classes or events are not evaluated, and the Judges Committee can deny a request. The party requesting a review does not receive the results unless it is a review of their own judging."],
  ['judges'], label='What Is NRHA JEEP?')

q('scoring', 'what-does-a-show-steward-do', 'What does an NRHA show steward do?',
  "A show steward protects exhibitors, judges, show management and the horses' welfare, and reports rule violations to show management and NRHA.",
  ["The Handbook lists the steward's duties as including protecting the interests of exhibitors, judges and show management and the welfare of the horses, and reporting any offense or violation of the rules to show management and NRHA. A steward can prefer charges against violators if show management does not properly handle a violation, and must send NRHA a complete report on how the competition was run.",
   "To be approved, an applicant must be at least 25, have been an NRHA General member in good standing for at least one calendar year, attend an NRHA Steward School and pass its testing. Licensed stewards re-test every two years. NRHA's milestones list the Show Stewards Program as approved in August 2009."],
  ['stew', 'mile'], label='What Does a Show Steward Do?')

q('scoring', 'what-happens-if-an-exhibitor-misbehaves', 'Can a judge remove a rider from a show?',
  "Yes. A judge may remove any contestant who shows disrespect or misconduct that makes the contestant or the show unprofessional. Misconduct is also a no score.",
  ["The Rules for Judging give the judge authority to remove any contestant from a show he or she is judging if the contestant shows disrespect or misconduct so as to render himself or the show in an unprofessional manner.",
   "The list of no-score offenses also includes disrespect or misconduct by the exhibitor, and the judge may excuse a horse at any time while in the arena for unsafe conditions or improper exhibition by the horse or rider."],
  ['rfj'], label='Can a Judge Remove a Rider?')

q('scoring', 'what-is-the-fine-for-a-missing-exhibitor-number', 'What is the fine for a missing exhibitor number?',
  "Failing to display an exhibitor number, or displaying the wrong one, is a $25 fine under the Rules for Judging. It is a fine, not a scoring penalty.",
  ["The Rules for Judging list failure to display an exhibitor number, or displaying an incorrect number, as a $25 fine. The Judges' Guide says the scribe should note the problem on the score sheet and report it to the Show Representative or Show Steward, who then note it on their Show Report."],
  ['rfj', 'jg'], label='Fine for a Missing Exhibitor Number')

# ---------------------------------------------------------------- PENALTIES
q('penalties', 'what-earns-a-no-score-in-reining', 'What earns a "no score" in reining?',
  "A no score comes from things like illegal equipment, abuse, whips or bats, tie downs, skipping the equipment check, misconduct or improper attire.",
  ["The Rules for Judging list the no-score offenses. They include breaking a law on the care and exhibition of horses; abuse of an animal in the arena or evidence of abuse before or during the run; illegal equipment, bits, bosals or curb chains, including wire; tack collars, tie downs or nose bands; whips or bats; devices that alter the circulation of the tail; and belly bands or wraps.",
   "Also on the list: failing to dismount and present the horse and equipment for inspection, disrespect or misconduct by the exhibitor, closed reins where they are not allowed, Bluetooth headsets or electronic communication devices in Category 2 and 6 aged events, and failure to wear the required western attire.",
   "Judges may also require any unsafe, unfair-advantage or inhumane equipment to be removed or altered, and may excuse a horse at any time for unsafe conditions."],
  ['rfj'], label='What Earns a No Score in Reining?')

q('penalties', 'what-scores-a-zero-in-reining', 'What scores a zero in reining?',
  "A zero comes from two hands on the reins, not completing the pattern as written, maneuvers out of order, a fall, a dropped rein in motion or an extra maneuver.",
  ["The Rules for Judging list the offenses that score a zero. They include more than the index finger between the reins, two hands or changing hands, and failure to complete the pattern as written; maneuvers out of the specified order or more than a quarter of a circle out of order; and adding unspecified maneuvers such as backing more than two strides or turning more than ninety degrees.",
   "Also scoring a zero: equipment failure that delays completion of the pattern, balking or refusal of a command that delays the performance, running away or failing to guide so the pattern cannot be followed, not being in a lope for one-half circle or one-half the length of the arena, over spins of more than a quarter turn, a fall by horse or rider, a rein that contacts the ground while the horse is in motion, and, in run-around patterns, a rollback that crosses the center line.",
   "Two-hand classes such as Snaffle Bit, Hackamore, Green and designated Ride & Slide classes are exceptions to the two-hand rule."],
  ['rfj'], label='What Scores a Zero in Reining?')

q('penalties', 'what-are-the-five-point-penalties', 'What are the five-point penalties in reining?',
  "Five points come off for spurring ahead of the cinch, using a hand for fear or praise, holding the saddle, dropping to knees or hocks, or blatant disobedience.",
  ["The Rules for Judging list these five-point penalties: spurring in front of the cinch; using either hand to instill fear or praise; untangling or straightening the latigo or the horse's mane while the horse is in motion; holding the saddle with either hand; a horse dropping to its knees or hocks; and blatant disobedience, including but not limited to kicking, biting, bucking, rearing and striking.",
   "The saddle-holding penalty has exceptions: Freestyle Reining, Entry Level, Youth 10 & Under Short Stirrup, and riders age 65 and older in Non Pro classes, with age counted as of January 1."],
  ['rfj'], label='What Are the 5-Point Penalties?')

q('penalties', 'what-are-the-two-point-penalties', 'What are the two-point penalties in reining?',
  "Two points come off for a break of gait, freezing up in spins or rollbacks, loping early on walk-in patterns, or not passing the marker before a stop.",
  ["The Rules for Judging list these two-point penalties: a break of gait; freezing up in spins or rollbacks; on walk-in patterns, loping before reaching the center of the arena or failing to stop or walk before a lope departure; on run-in patterns, failing to be in a lope before the first marker, or breaking gait before it; and not completely passing the specified marker before starting a stop.",
   "Simple lead changes are allowed in NRHA Green, Ride & Slide, Para-Reining and Short Stirrup classes, and no break of gait penalty applies during the lead change in those classes."],
  ['rfj'], label='What Are the 2-Point Penalties?')

q('penalties', 'what-is-the-penalty-for-being-out-of-lead', 'What is the penalty for being out of lead?',
  "One point for each quarter of a circle, or any part of one, that the horse is out of lead. A lead change one stride late costs ½ point where one is required.",
  ["The Rules for Judging require a judge to penalize one point each time a horse is out of lead in circles or eights. The penalty is cumulative: one point is added for each quarter of the circumference of a circle, or any part of it, that the horse is out of lead.",
   "A judge must also penalize ½ point for a lead change delayed by one stride where the pattern requires a change.",
   "The Judges' Guide notes that no lead is specified on run downs, along the side or through the middle of the arena, so changing leads there is not penalized."],
  ['rfj', 'jg'], label='Penalty for Being Out of Lead')

q('penalties', 'what-is-the-penalty-for-starting-a-circle-at-a-jog', 'What is the penalty for jogging into a circle or out of a rollback?',
  "Starting a circle at a jog or leaving a rollback at a walk or jog costs ½ point up to two strides, and 2 points beyond two strides but short of half a circle.",
  ["The Rules for Judging say to deduct one half point for starting a circle at a jog, or exiting a rollback at a walk or jog, for up to two strides. Beyond two strides but less than one half circle, or one half the arena, the deduction is two points.",
   "The Judges' Guide gives the reason: a horse is required to be in a lope throughout the reining pattern. Not being in a lope for one half circle or one half the length of the arena scores a zero."],
  ['rfj', 'jg'], label='Penalty for Jogging Into a Circle')

q('penalties', 'what-is-the-penalty-for-over-or-under-spinning', 'What is the penalty for over-spinning or under-spinning?',
  "Over or under spinning up to ⅛ turn is ½ point, up to ¼ turn is 1 point, and more than ¼ turn on an over spin scores a zero. Only one such penalty per maneuver.",
  ["The Rules for Judging deduct one half point for over or under spinning up to one eighth of a turn and one point for up to one quarter of a turn. A horse can be assessed only one over or under spin penalty per maneuver.",
   "The Judges' Guide adds that if a horse over spins by more than a quarter of the circumference, an additional maneuver is deemed to have been included and a zero is applied. If a horse under spins by more than a quarter and is properly realigned before the next maneuver, it is treated as a freeze up in the spin and carries a two-point penalty.",
   "The first eighth is measured allowing a shoulder width of tolerance, but that tolerance is not used to decide between the half-point, one-point and zero outcomes."],
  ['rfj', 'jg'], label='Penalty for Over or Under Spinning')

q('penalties', 'what-are-the-run-around-lead-penalties', 'What are the lead penalties on a run-around?',
  "On a run-around, being off the required lead costs 1 point from the turn to the halfway point at the end wall, and 2 points beyond it until the run down begins.",
  ["In patterns that require a run-around the end of the arena, the horse must be on a specific lead while rounding the end. The Rules for Judging penalize failure to be on the correct lead one point from the turn to the halfway position at the end wall, and two points beyond the halfway point to the beginning of the run down.",
   "The Judges' Guide adds that NRHA has determined there is no correct lead on a straight line, so changing leads in a straight line is not penalized, although it may show resistance that is dealt with in the maneuver score."],
  ['rfj', 'jg'], label='Run-Around Lead Penalties')

q('penalties', 'what-is-the-wall-penalty-in-reining', 'What is the wall penalty in reining?',
  "On patterns with a run-around, a horse must stay at least 20 feet off the side of the arena when approaching a stop or rollback, or lose ½ point.",
  ["The Rules for Judging set a one half point penalty for failure to remain a minimum of twenty feet from the side of the arena when approaching a stop or rollback. The Judges' Guide describes it as the wall penalty and ties it to patterns that require a run around the end of the arena.",
   "A related center penalty applies in patterns with a run-around: one half point for failing to stay at least 10 feet from either side of the center of the arena when approaching a stop or rollback, with the distance at the judge's discretion in small arenas."],
  ['rfj', 'jg'], label='What Is the Wall Penalty?')

q('penalties', 'how-many-hands-can-you-use-in-reining', 'How many hands can a rider use in reining?',
  "One. The rein hand stays palm down on top of the reins, with at most the index finger between split reins. Two-hand classes and Freestyle are the exceptions.",
  ["Under the Rules for Judging, only one hand may be used on the reins and it must not be changed. Exceptions that allow two hands are Snaffle Bit, Freestyle, Green, Entry Level Ride & Slide and Para-Reining classes. Green, Ride & Slide and Para-Reining riders may use one or two hands at any time. Category 2 and 6 aged events may allow two hands if the aged show conditions are met.",
   "Riding one-handed, the hand must be held in a traditional western fashion, palm down and on top of the reins. Only the index or first finger, or no fingers, may be between split reins. More than the index finger, two hands or changing hands scores a zero.",
   "The free hand may straighten excess rein as long as it stays behind the rein hand. Altering rein tension or length between the bridle and the rein hand is use of two hands."],
  ['rfj'], label='How Many Hands Can a Rider Use?')

q('penalties', 'what-happens-if-a-reining-horse-falls', 'What counts as a fall in reining?',
  "A fall by horse or rider scores a zero in NRHA reining. The Handbook says a horse has fallen when its shoulder, hip or underline touches the ground.",
  ["The Rules for Judging list a fall to the ground by horse or rider among the offenses that score a zero. They define the horse as having fallen when its shoulder, hip or underline touches the ground.",
   "A dropped rein is a separate zero offense: dropping a rein that contacts the ground while the horse is in motion."],
  ['rfj'], label='What Counts as a Fall in Reining?')

q('penalties', 'what-happens-if-you-go-off-pattern', 'What happens if a rider goes off pattern?',
  "Failing to complete the pattern as written scores a zero, as does doing maneuvers out of order by more than a quarter of a circle or adding maneuvers.",
  ["The Rules for Judging list failure to complete the pattern as written as a zero. So is performing the maneuvers other than in the specified order, or exceeding one quarter of a circle out of order, and including maneuvers that are not specified, such as backing more than two strides or turning more than ninety degrees.",
   "The Patterns section says patterns are worked as stated, not as drawn, and the Rules for Judging make the judges the sole persons who decide whether a rider completed the pattern as written."],
  ['rfj', 'pat'], label='What If a Rider Goes Off Pattern?')

q('penalties', 'can-a-zero-or-no-score-place-in-a-class', 'Can a zero or a no score place in a reining class?',
  "Not in a go-round or single go-round class, and neither can advance in a multi-go event. A zero can still be paid in a finals if too few horses qualify.",
  ["The Rules for Judging state that neither a no score nor a zero is eligible to place in a go round or a single go round class, and neither may advance in a multi-go event.",
   "In multi-go events, finals-qualifying horses that get a zero or scratch remain eligible for payouts, with a zero placing higher than a scratch, when not enough horses qualify for total purse distribution. Any undistributed portion of the purse is retained by show management."],
  ['rfj'], label='Can a Zero or No Score Place?')
