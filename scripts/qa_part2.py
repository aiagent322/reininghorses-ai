"""Maneuver, pattern, equipment and show-day questions. Facts: 2026 NRHA Handbook (Judges' Guide, Patterns, Rules for Judging, Show Rules)."""
import json
from pathlib import Path
from qa_core import q

ROOT = Path(__file__).resolve().parents[1]
PAT = json.loads((ROOT / 'data/patterns.json').read_text(encoding='utf-8'))
NUM = sorted([k for k in PAT if k.isdigit()], key=int)

# ---------------------------------------------------------------- MANEUVERS
q('maneuvers', 'what-is-a-sliding-stop', 'What is a sliding stop in reining?',
  "A sliding stop slows the horse from a lope by bringing the hind legs under it, locked, sliding on the hind feet while the front legs keep moving in cadence.",
  ["The Judges' Guide defines stops as the act of slowing the horse from a lope to a stop position by bringing the hind legs under the horse in a locked position, sliding on the hind feet. The horse should enter the stop by bending the back and bringing the hind legs further under the body while maintaining forward motion, ground contact and cadence with the front legs.",
   "Throughout the stop the horse should continue in a straight line while keeping ground contact with the hind feet."],
  ['jg'], label='What Is a Sliding Stop?')

q('maneuvers', 'how-do-you-teach-a-sliding-stop', 'How do you teach a sliding stop?',
  "NRHA describes the stop; trainers teach it. Al Dunning, Casey Deary and Brad Barkemeyer publish their steps, from walk and trot stops to a rundown.",
  ["NRHA's Judges' Guide describes what a correct stop looks like (see What is a sliding stop in reining?). The how-to below comes from trainers' own published articles and video pages, each named, and these are their methods, not NRHA rules.",
   "Al Dunning's Horse & Rider article says to ask for the stop on a down stride of the leading front foot, counting the footfalls silently, so the horse has time to bring its hind legs under and drive into the ground. His cue order is to sit, drop the heels, say \"whoa,\" and then pick up the reins. Picking up the reins first makes the horse hollow its back, stiffen and brace against the bit. He says the horse needs adequate forward motion and a straight line before the stop.",
   "At a 2023 Alberta clinic reported by Horse Journals, Dunning had riders working on sliding stops first stop their horses from the word \"whoa\" alone, then with the reins only, then by simply quitting riding. He said a horse that stops all three ways should be able to perform good sliding stops. He also said stopping should work from any gait, so riders start by halting from a walk and build up to sliding stops, and that a horse that charges off in the run-down should be brought back to a trot.",
   "Brad Barkemeyer's Horse&Rider OnDemand lessons introduce the stop in stages: at the walk, the trot and the lope. The fence drill is for a horse that can already stop in a straight line at the walk, trot and lope, and is meant to help it stop and engage its hindquarters.",
   "Casey Deary, in Horse Illustrated (July 2020), describes how to ride the stop once the horse is ready. Cue clearly for a run, not a slow lope, with the horse speeding up each stride. Sit back with the shoulders behind the hips and the feet ahead of them, say \"whoa,\" and let the hindquarters drop while you stay quiet through a stride or two. The ideal stop happens on a loose rein. The article adds that most horses need a slider-type hind shoe, so talk to your farrier first, and that a horse that resists stopping should be checked for soundness, teeth, joints and comfortable equipment."],
  ['jg', 'dunning_steps', 'dunning_clinic', 'barkemeyer_walk', 'barkemeyer', 'deary'], label='How Do You Teach a Sliding Stop?')

q('maneuvers', 'what-is-a-spin-in-reining', 'What is a spin in reining?',
  "A spin is a series of 360-degree turns over a stationary inside hind leg, with the hindquarters fixed in one spot at the start and kept there throughout.",
  ["The Judges' Guide defines spins as a series of 360-degree turns executed over a stationary inside hind leg. Propulsion comes from the outside rear leg and the front legs, and contact should be made with the ground by a front leg.",
   "The location of the hindquarters should be fixed at the start of the spin and maintained throughout. The guide suggests judges watch for the horse to stay in the same location rather than watching for a stationary inside leg, which lets them focus on cadence, attitude, smoothness, finesse and speed."],
  ['jg'], label='What Is a Spin in Reining?')

q('maneuvers', 'what-is-a-rollback', 'What is a rollback in reining?',
  "A rollback is a 180-degree reversal: run to a stop, roll the shoulders back over the hocks and leave at a lope in one continuous motion, with no hesitation.",
  ["The Judges' Guide defines a rollback as a 180 degree reversal of forward motion, completed by running to a stop, rolling the shoulders back to the opposite direction over the hocks, and departing in a lope, all as one continuous motion.",
   "The Handbook states no hesitation, but the guide says a slight pause to regain footing or balance should not be deemed hesitation. The horse should not step ahead or back up before rolling back."],
  ['jg'], label='What Is a Rollback in Reining?')

q('maneuvers', 'what-are-circles-in-reining', 'What are the circles in a reining pattern?',
  "Circles are lope maneuvers of set size and speed. Small slow circles must look clearly different from large fast ones and match left to right.",
  ["The Judges' Guide describes circles as maneuvers at the lope, of designated size and speed, that demonstrate control, willingness to guide, and degree of difficulty in speed and speed changes. They must be run in the area of the arena named in the pattern and must have a common center point.",
   "There must be a clearly defined difference in speed and size between a small, slow circle and a large, fast circle. The small slow circles to the right should be similar to those to the left, and the large fast right circles similar to the large fast left circles."],
  ['jg'], label='What Are Circles in Reining?')

q('maneuvers', 'what-is-a-flying-lead-change', 'What is a lead change in reining?',
  "A lead change switches the leading legs, front and rear, at the lope at the spot the pattern names. Both pairs must change in one stride to avoid a penalty.",
  ["The Judges' Guide defines lead changes as the act of changing the leading legs of the front and rear pairs of legs, at a lope, when changing the direction traveled. The change must be executed at a lope with no change of gait or speed, in the exact position in the arena that the pattern specifies.",
   "The change of front and rear leads must take place within the same stride to avoid penalty. Late changes where the pattern requires one cost points; see the question on out-of-lead penalties."],
  ['jg', 'rfj'], label='What Is a Lead Change in Reining?')

q('maneuvers', 'what-is-a-simple-lead-change', 'What is a simple lead change and where is it allowed?',
  "A simple lead change drops to a jog for a stride to change leads. Allowed in Green, Ride & Slide, Para-Reining and Short Stirrup with no break-of-gait penalty.",
  ["The Judges' Guide says that in classes that allow simple lead changes, riders may perform one anywhere in the pattern where a lead change is necessary. The ideal change is to jog for one stride. In decreasing order of difficulty, less credit goes to jogging more than one stride, walking rather than jogging, stopping during the change, and more than one attempt.",
   "The Rules for Judging say simple lead changes are allowed in NRHA Green, Ride & Slide, Para-Reining and Short Stirrup classes, with no break of gait penalty during the change. The Patterns section adds that Green classes use NRHA patterns with simple lead changes allowed.",
   "The guide allows a quarter circle coming into the change and a quarter circle going past it as a safe zone where only out-of-lead penalties apply."],
  ['jg', 'rfj', 'pat'], label='What Is a Simple Lead Change?')

q('maneuvers', 'what-is-a-run-down-in-reining', 'What is a run down or run-around in reining?',
  "Run downs go through the middle or along the side of the arena; run-arounds go around the end. Both should show control and a gradual increase in speed.",
  ["The Judges' Guide describes run downs as runs through the middle of the arena, and describes run-arounds as runs along the side and ends of the arena. Both should demonstrate control and a gradual increase in speed to the stop.",
   "On a run-around, the horse must be on a specific lead while rounding the end, and penalties apply if it is not. No lead is specified on a straight run down, so changing leads there is not penalized."],
  ['jg'], label='What Is a Run Down in Reining?')

q('maneuvers', 'what-is-a-backup-in-reining', 'How far must a reining horse back up?',
  "A backup is a straight-line reverse of at least 10 feet (3 meters). Most patterns say to back to the center of the arena or at least ten feet.",
  ["The Judges' Guide defines a backup as a maneuver requiring the horse to move in reverse in a straight line for a required distance, at least 10 feet.",
   "Pattern descriptions word the distance as to the center of the arena or at least ten feet (three meters), or simply at least ten feet. Backing more than two strides when it is not specified is an extra maneuver and scores a zero."],
  ['jg', 'pat', 'rfj'], label='How Far Must a Horse Back Up?')

q('maneuvers', 'what-does-hesitate-mean-in-reining', 'What does "hesitate" mean in a reining pattern?',
  "To hesitate is to pause in a relaxed manner at a set point. Every NRHA pattern ends with a hesitation that tells the judges the run is complete.",
  ["The Judges' Guide defines to hesitate as the act of demonstrating the horse's ability to pause in a relaxed manner at a designated time in the pattern. All NRHA patterns require a hesitation at the end of the final maneuver to indicate to the judges that the pattern is complete.",
   "Rollbacks, by contrast, are marked no hesitation in the pattern descriptions."],
  ['jg', 'pat'], label='What Does Hesitate Mean in Reining?')

q('maneuvers', 'what-is-the-walk-in-and-jog-in', 'What is the walk-in or jog-in?',
  "The walk-in takes the horse from the gate to the center to begin. On a jog-in the horse must jog over half the distance or the run scores a zero.",
  ["The Judges' Guide says the walk-in brings the horse from the gate to the center of the arena to begin its pattern. The horse should look relaxed and confident, and any action that creates the appearance of intimidation, including starting and stopping or checking, is marked down in the first maneuver score.",
   "On a jog-in, horses must jog the majority, over half the distance, of the way to the center. Failing to do so scores a zero for failure to complete the pattern as written. Pattern 11 requires the jog; in several other center-start patterns show management may require it, and must post that requirement."],
  ['jg', 'pat'], label='What Is the Walk-In or Jog-In?')

q('maneuvers', 'why-do-some-patterns-have-four-and-a-quarter-spins', 'Why do some patterns call for 4¼ spins?',
  "The extra quarter turn leaves the horse facing the wall or fence named in the pattern. Patterns 1, 7, 9, 10, 12 and 16 use it for one spin direction.",
  ["In the patterns that use it, the description says to complete four and one-quarter spins so that the horse is facing a named wall or fence: the left wall in Patterns 1, 7, 9, 10 and 12, and the right wall in Pattern 16.",
   "The other NRHA patterns call for four spins in each direction. Youth patterns A and B call for fewer, as the pages for those patterns show. An over spin of more than a quarter turn scores a zero, so the quarter is the only extra turn allowed."],
  ['pat', 'rfj'], label='Why Do Patterns Have 4¼ Spins?')

# ---------------------------------------------------------------- PATTERNS (overview)
q('patterns', 'how-many-nrha-patterns-are-there', 'How many NRHA reining patterns are there?',
  "The Handbook prints Patterns 1 to 18 plus youth Patterns A and B. Only these may be used at NRHA events, apart from Entry Level Ride & Slide and Para-Reining.",
  ["The Patterns section of the 2026 NRHA Handbook prints Patterns 1 to 18 and two short youth patterns, A and B, which are to be used for Youth 10 & Under Short Stirrup and Para-Reining only.",
   "With the exception of Entry Level Ride & Slide and Para-Reining classes, these are the only patterns to be used at NRHA events. Green classes use NRHA patterns with simple lead changes allowed. Show management hosting Category 11 or 13 classes may ask the Executive Committee to approve modified patterns after a review and recommendation from the Judges Committee."],
  ['pat', 'show'], label='How Many NRHA Patterns Are There?')

q('patterns', 'are-patterns-worked-as-stated-or-as-drawn', 'Are patterns worked as drawn or as written?',
  "As written. The Handbook says patterns are worked as stated, and the drawn pattern only gives a general idea of how it looks in the arena.",
  ["The Patterns section opens by saying the patterns are to be worked as stated, not as drawn. The drawing is only there to give the general idea of what the pattern will look like in the arena.",
   "Each pattern is drawn with the bottom of the page as the end of the arena entered by contestants. If an arena has only one gate and it is in the exact middle of the side, that side represents the right side of the page."],
  ['pat'], label='Are Patterns Worked as Drawn?')

q('patterns', 'where-are-the-reining-arena-markers', 'Where are the markers in a reining arena?',
  "Markers go on the wall or fence at the center of the arena and at least 50 feet from each end wall. A stop \"beyond\" a marker starts after the horse passes it.",
  ["The Patterns section says markers are placed on the wall or fence of the arena at the center and at least 50 feet (15 meters) from each end wall.",
   "Where a pattern calls for a stop beyond a marker, the horse should begin its stop after passing the specified marker. A horse that does not completely pass the marker before starting the stop takes a two-point penalty."],
  ['pat', 'rfj'], label='Where Are the Reining Arena Markers?')

q('patterns', 'when-does-judging-start-and-stop', 'When does judging start and stop in a reining run?',
  "Judging starts as soon as the horse enters the arena and stops after the last maneuver. Faults before the pattern begins are scored under the rules for judging.",
  ["The Patterns section says all horses are judged immediately upon entering the arena, and judging ceases after the last maneuver. Any fault incurred before the pattern begins is scored according to the rules for judging.",
   "That is why the walk-in and jog-in count in the first maneuver score, and why a horse that lopes early on a walk-in pattern takes a two-point penalty."],
  ['pat', 'jg', 'rfj'], label='When Does Judging Start and Stop?')

_runin = [n for n in NUM if PAT[n]['start'].startswith('run-in')]
_center = [n for n in NUM if 'center' in PAT[n]['start'] and PAT[n]['start'].startswith(('walk', 'jog'))]
_lopein = [n for n in NUM if PAT[n]['start'].startswith('lope to the center')]
_runaround = [n for n in NUM if PAT[n]['start'].startswith('lope up')]
assert sorted(_runin + _center + _lopein + _runaround, key=int) == NUM, (_runin, _center, _lopein, _runaround)

def _nums(xs):
    xs = list(xs)
    return ', '.join(xs[:-1]) + ' and ' + xs[-1] if len(xs) > 1 else xs[0]

q('patterns', 'which-patterns-start-from-the-center-and-which-start-with-a-run', 'Which patterns start at the center and which start with a run?',
  "Patterns 2, 4, 5, 6, 8, 11, 13, 14 and 15 start at the center; 1, 7, 9, 10, 12 and 16 are run-ins; 3 is a run-around start; 17 and 18 lope to the center.",
  ["From the 2026 pattern descriptions: " + f"Patterns {_nums(_center + ['11'] if '11' not in _center else _center)} begin at the center of the arena, facing the left wall or fence, and the horse walks or jogs in (Pattern 11 requires a jog). "
   f"Patterns {_nums(_runin)} are run-in patterns that open with a run. Pattern 3 opens with a lope up the left side of the arena and a run-around. Patterns {_nums(_lopein)} start on the left lead and continue to the center without stopping or breaking gait.",
   "Walk-in patterns carry their own two-point penalties for loping before the center or not stopping or walking first, and run-in patterns for not being in a lope before the first marker. Youth Pattern A starts at the center and Pattern B with a lope up the right side."],
  ['pat', 'rfj'], label='Which Patterns Start at the Center?')

q('patterns', 'may-show-management-require-a-jog-in', 'Can show management require a jog to the center?',
  "Yes, on center-start patterns. Show management may require a jog to center to help the schedule and must post it. Pattern 11 always requires a jog.",
  ["The center-start patterns say horses may walk or jog to the center of the arena, and that to assist with the show schedule, show management may require horses to be jogged to center. Show management is responsible for posting the requirement. Horses must walk or stop before starting the pattern.",
   "Pattern 11 states that horses must jog to the center, and refers to the Judges' Guide for the jog-in description."],
  ['pat', 'jg'], label='Can Management Require a Jog-In?')

# ---------------------------------------------------------------- PATTERNS (one per pattern)
def _short(n, p):
    k = p['n']
    last = p['steps'][-1]
    first = p['steps'][0]
    st = {'run-in': 'with a run', 'walk or jog': 'at the center', 'jog to the center': 'at the center after a jog-in',
          'lope up': 'with a run-around', 'lope to the center': 'at the center after a lope-in'}
    where = next(v for key, v in st.items() if p['start'].startswith(key))
    cands = [
        f"Pattern {n} has {k} steps. It starts {where}, opens with {first} and ends with a {last}. Order of maneuvers from the 2026 NRHA Handbook.",
        f"Pattern {n} has {k} maneuver steps, starts {where} and ends with a {last}. Maneuver order from the 2026 NRHA Handbook.",
        f"NRHA Pattern {n}: {k} steps, starts {where}, ends with a {last}. Maneuver order from the 2026 NRHA Handbook.",
    ]
    for c in cands:
        if 120 <= len(c) <= 160:
            return c
    raise AssertionError((n, [len(c) for c in cands], cands))

for n in NUM + ['A', 'B']:
    p = PAT[n]
    steps = p['steps']
    youth = n in ('A', 'B')
    outline = '<ol>' + ''.join(f'<li>{s[0].upper() + s[1:]}</li>' for s in steps) + '</ol>'
    paras = [f"Pattern {n} starts this way: {p['start']}. The numbered steps in order are:", outline]
    if youth:
        paras.append("The Handbook says this pattern is to be used for the Youth 10 & Under Short Stirrup and Para-Reining only. Youth 10 & Under Short Stirrup riders run Pattern A or B only.")
    else:
        paras.append("Like every NRHA pattern, it ends with a hesitation to show the judges the run is complete. Patterns are worked as stated in the Handbook, not as drawn, so use the NRHA pattern page for the exact wording and the diagram.")
    if n in ('1', '7', '9', '10', '12', '16'):
        paras.append("This pattern includes four and one-quarter spins in one direction, so the horse finishes the spin facing a named wall or fence.")
    slug = 'nrha-pattern-' + n.lower()
    title = f"What is NRHA Reining Pattern {n}?" if not youth else f"What is NRHA youth Pattern {n}?"
    q('patterns', slug, title, _short(n, p), paras, ['pat', 'hb'], label=f"NRHA Reining Pattern {n}" if not youth else f"NRHA Youth Pattern {n}")

# ---------------------------------------------------------------- EQUIPMENT
q('equipment', 'what-is-a-legal-snaffle-bit-in-nrha', 'What is a legal snaffle bit in NRHA?',
  "A conventional O-ring, egg-butt or D-ring snaffle with a ring 2 to 4 inches across, a smooth round, oval or egg-shaped mouthpiece and no curb chain.",
  ["The Rules for Judging say a snaffle bit means a conventional O-ring, egg-butt or D-ring snaffle with a ring no larger than 4 inches and no smaller than 2 inches. The inside of the ring must be free of rein, curb or headstall attachments that would provide leverage.",
   "The mouthpiece should be round, oval or egg-shaped, smooth and free of wire. It may be inlaid, but smooth or latex wrapped. The bars must be at least 5/16 inch in diameter measured 1 inch in from the cheek, with a gradual decrease to the center. An optional curb strap is acceptable; curb chains are not. The same requirements apply in every class where a rider may use a snaffle."],
  ['rfj'], label='What Is a Legal Snaffle Bit in NRHA?')

q('equipment', 'what-is-a-legal-hackamore-in-nrha', 'What is a legal hackamore in NRHA?',
  "A round, braided rawhide or leather bosal with a non-metal flexible core. Horsehair bosals and mechanical hackamores are illegal.",
  ["The Rules for Judging say a hackamore must be round and made of uniform braided rawhide or leather with a non-metal flexible core. The noseband must measure at least 5½ inches of smooth rawhide or leather before any braided buttons, with a maximum diameter of 3/4 inch at the cheek and at least 1/2 inch in diameter overall.",
   "There must be at least one finger space, about 3/4 inch, between the bosal and the nose, and the bosal must be soft and flexible. No rigid material may be under the jaws or on the noseband, however padded or covered. Horsehair bosals are prohibited, and the so-called mechanical hackamore is illegal. Illegal bosals earn a no score."],
  ['rfj'], label='What Is a Legal Hackamore in NRHA?')

q('equipment', 'what-is-a-standard-western-bit', 'What is a standard western bit in NRHA?',
  "A curb bit with shanks up to 8½ inches, a port no higher than 3½ inches and one point of pull. Slip or gag bits, donuts and flat polo mouthpieces are out.",
  ["The Rules for Judging define a curb bit as one with a solid or broken mouthpiece, shanks, and leverage action, free of any mechanical device. A standard western bit has a maximum shank length of 8½ inches, which may be fixed or loose, and only one point of pull.",
   "Mouthpiece bars must be round, oval or egg-shaped, smooth and free of wire, 5/16 to 3/4 inch in diameter measured 1 inch from the cheek, with nothing protruding more than 1/8 inch below the bar. The port may be no higher than 3½ inches, with rollers and covers acceptable. Broken mouthpieces, half-breeds and spades are standard. Slip or gag bits, donuts and flat polo mouthpieces are not acceptable.",
   "A curb strap or chain is required with a curb bit. It must be at least ½ inch wide, lie flat against the jaw and be free of barbs, wire and twists."],
  ['rfj'], label='What Is a Standard Western Bit?')

q('equipment', 'are-bit-guards-legal-in-reining', 'Are bit guards legal in NRHA reining?',
  "Yes, if the guard is a soft, flexible round disk, about 3.5 inches across with a 1-inch center hole, not fixed to the bit shank.",
  ["The Rules for Judging say a bit guard is legal as long as it is a round disk that is soft and flexible. A standard guard is used to gently stop the bit from pinching at the corner of the horse's mouth and is 3.5 inches in diameter. The middle hole should have a 1-inch diameter opening and should not be fixed in any way to the shank of the bit."],
  ['rfj'], label='Are Bit Guards Legal in Reining?')

q('equipment', 'what-reins-can-be-used-in-nrha-reining', 'What kinds of reins can be used in NRHA reining?',
  "Split reins or a romal, ridden one-handed. Closed reins are allowed only in two-hand snaffle and bosal classes, Short Stirrup, Para-Reining and Ride & Slide.",
  ["Under the Rules for Judging, closed reins earn a no score unless they are standard romal reins or mecates on snaffle bits and bosals in classes where two hands are allowed, or are used in Youth 10 & Under Short Stirrup, Para-Reining and Ride & Slide classes.",
   "With a romal, the reins may pass through the hand only once. The hand closes around the reins with the wrist straight and relaxed, the thumb on top and no fingers between the reins. The free hand may hold the romal in a relaxed position as long as there are at least 16 inches of romal from the free hand to the reining hand.",
   "Using the free hand to change rein tension or length between the bridle and the reining hand counts as two hands and scores a zero, except where the horse is allowed to be completely stopped."],
  ['rfj'], label='What Reins Are Allowed in Reining?')

q('equipment', 'what-do-nrha-riders-wear', 'What attire is required in NRHA classes?',
  "Western tack and attire: a long-sleeve collared shirt, western hat or safety helmet, boots, western saddle and bridle. Sweatshirts are not allowed.",
  ["The Show Rules make appropriate western tack and western attire mandatory. That includes a long sleeve shirt with collar and buttons, snaps or zipper, a western hat or safety helmet, boots, a western saddle and a western bridle. Long sleeves must be rolled down, and all types of sweatshirts are not permissible. Sweaters, vests or jackets may be worn over an appropriate shirt.",
   "Chaps are recommended in every class with $2,000 or more in added money, with Freestyle exempt based on its conditions. Failure to use appropriate attire results in a no score. A certified ASTM/SEI helmet is optional in all Para-Reining classes and any time a Para-Reining rider is mounted.",
   "All horses must be ridden astride."],
  ['show'], label='What Attire Is Required in NRHA?')

q('equipment', 'what-equipment-is-banned-in-nrha-reining', 'What equipment is banned in NRHA reining?',
  "Tie downs, tack collars, nose bands, whips and bats, belly wraps, wire on bits or chains, tail-altering devices and illegal bits or bosals all earn a no score.",
  ["The Rules for Judging list these as no-score equipment violations: illegal equipment, including wire on bits, bosals or curb chains; illegal bits, bosals or curb chains; tack collars, tie downs or nose bands; whips or bats; any attachment that alters the circulation of the tail; and belly bands, belly wraps or other material wrapped around the belly.",
   "Weighted tails are legal, but any device attached directly to the tailbone or that alters the circulation of the tail is prohibited. Judges may also require removal or alteration of any equipment they consider unsafe, an unfair advantage or inhumane. Para-Reining allowances differ and include whips among the permitted provisions."],
  ['rfj'], label='What Equipment Is Banned in NRHA?')

q('equipment', 'what-happens-at-the-pre-and-post-check', 'What is the pre- and post-check?',
  "Riders must dismount and present the horse with the bridle dropped for an equipment check by a judge. Skipping it earns a no score.",
  ["The Rules for Judging require all riders to dismount, with the horse presented and the bridle dropped by the rider or a designated representative. The designated judge checks the horse and equipment in or near the arena, before or after the run.",
   "If the equipment judge finds cause for a no score, the exhibitor, trainer or guardian may accept it, or ask the other judges to confer. For a youth exhibitor, if no parent, trainer or guardian is present, all parties are assumed to agree to abide by the exhibitor's decision. Failure to comply with the rule is a no score.",
   "Para-Reining riders are exempt from dismounting if an assistant with a halter and lead rope is present."],
  ['rfj'], label='What Is the Pre- and Post-Check?')

q('equipment', 'how-old-must-a-horse-be-to-show-in-nrha', 'How old must a horse be to show in NRHA events?',
  "No horse may be shown in NRHA events before its 3-year-old year. Category 2 Snaffle Bit or Hackamore classes are limited to 3, 4 and 5 year olds.",
  ["The Show Rules state that no horse may be shown before its 3-year-old year in NRHA events. Category 2 Snaffle Bit or Hackamore classes are limited to 3, 4 and 5 year old horses, and the Handbook allows combinations such as 3 year old, 4 and under, or 4 and 5 year old classes."],
  ['show'], label='How Old Must a Horse Be to Show?')

q('equipment', 'what-electronics-are-banned-in-aged-events', 'Are headsets allowed in NRHA aged events?',
  "No. Bluetooth headsets and electronic communication devices in Category 2 and 6 aged events earn a no score. Para-Reining allows audio equipment.",
  ["The Rules for Judging list the use of Bluetooth headsets or electronic communication devices in Category 2 and 6 aged events as a no score.",
   "The Para-Reining allowances in the same rules list audio communication equipment among the general provisions a Para-Reining rider may use."],
  ['rfj'], label='Are Headsets Allowed in Aged Events?')

# ---------------------------------------------------------------- SHOW DAY (scoring category)
q('scoring', 'how-is-the-running-order-set', 'How is the running order set in an NRHA class?',
  "By a draw. Horses run as drawn, and the draw must be available to exhibitors at least one hour before the first horse enters.",
  ["The Show Rules say the working order of a class is determined by a draw, and all horses must run as drawn, except where an event runs multiple arenas at once and one arena keeps the draw order while the other flexes.",
   "The class draw must be available to exhibitors at least one hour before the first horse enters the arena. If entries close the night before, the draw must be posted by 10:00 p.m. on the closing date. An entrant who misses their turn is disqualified from that go-round except in unusual and unavoidable circumstances, and each case is decided by the class judges."],
  ['show'], label='How Is the Running Order Set?')

q('scoring', 'how-many-horses-can-a-rider-show-in-a-class', 'How many horses can a rider show in one class?',
  "Up to three. A horse may be entered only once per class, and riders with more than one horse should have at least eight horses between their runs.",
  ["The Show Rules say a rider may not show more than three horses in an NRHA class. If a rider rides more than one horse, there should be a spread of at least eight horses between runs, or the maximum possible when entries are limited. In a hand-drawn finals, a rider may accept a draw with fewer than eight between runs.",
   "A horse may be entered only once per class. When classes run concurrently, a rider may show three horses per class but a horse may be shown only once."],
  ['show'], label='How Many Horses Can a Rider Show?')

q('scoring', 'when-are-reining-scores-official', 'When are NRHA scores official, and can I see the score sheets?',
  "Score sheets must be posted within one hour of the class, and scores are official 30 minutes after the day's last horse. Corrections stop when the judge leaves.",
  ["The Show Rules require judges' score sheets to be posted for NRHA approved classes, available for review within one hour of class completion. If photocopying is not possible, the originals must be available for supervised inspection.",
   "A reining is complete and the posted scores are official thirty minutes after the last horse of the day. Scores must be posted before the judge leaves the grounds, and corrections to a judge's score sheets cannot be made after the judge leaves. Corrections for inputting errors may be made at any time."],
  ['show'], label='When Are NRHA Scores Official?')
