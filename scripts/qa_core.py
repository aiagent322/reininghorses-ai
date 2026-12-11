"""Shared definitions for the reininghorses.ai /qa/ content: sources, categories and the q() helper.

Every fact in the Q&A comes from a page named in SRC. Where NRHA's pages give no answer,
nothing is stated, unless a named trainer's published article is added to SRC (type 'trainer').
"""
import re

HB = 'https://nrha.com/wp-content/uploads/2026/'
SRC = {
    'hb': ("NRHA, 2026 Handbook (PDF)", HB + "05/2026-NRHA-Handbook.pdf"),
    'rfj': ("NRHA Handbook, Rules for Judging (PDF)", HB + "04/rulesforjudging.pdf"),
    'jg': ("NRHA Handbook, Judges' Guide (PDF)", HB + "04/judgesguide.pdf"),
    'pat': ("NRHA Handbook, Patterns (PDF)", HB + "01/patterns.pdf"),
    'show': ("NRHA Handbook, Show Rules and Regulations (PDF)", HB + "01/showrules.pdf"),
    'gen': ("NRHA Handbook, General Rules and Regulations (PDF)", HB + "05/generalrules.pdf"),
    'free': ("NRHA Handbook, Freestyle Reining (PDF)", HB + "01/freestylereining.pdf"),
    'judges': ("NRHA Handbook, Judges (PDF)", HB + "01/judges.pdf"),
    'stew': ("NRHA Handbook, Show Stewards (PDF)", HB + "01/showstewards.pdf"),
    'mile': ("NRHA, Historic Milestones", "https://nrha.com/milestones/"),
    'about': ("NRHA, About Us", "https://nrha.com/about-us/"),
    'join': ("NRHA, Join NRHA", "https://nrha.com/join/"),
    'mde': ("NRHA, Million-Dollar Earners", "https://nrha.com/million-dollar-earners/"),
    'appr': ("NRHA, Apprentice Program", "https://nrha.com/apprentice/"),
    'entry': ("NRHA, Entry Level", "https://nrha.com/entry-level/"),
    'buy': ("NRHA, Buy A Pro", "https://nrha.com/buy-a-pro/"),
    'welf': ("NRHA, Health and Welfare", "https://nrha.com/welfare/"),
    'nom': ("NRHA, Breeder Portal (nomination, Sire & Dam, Markel Sales)", "https://nrha.com/breeders/"),
    'elig': ("NRHA, Eligibility", "https://nrha.com/eligibility/"),
    'hof': ("NRHA, Hall of Fame", "https://nrha.com/hall-fame/"),
    'rhf': ("Reining Horse Foundation", "https://reiningfoundation.com/"),
    'hof26': ("NRHA, 2026 Hall of Fame inductees", "https://nrha.com/news/national-reining-horse-association-announces-2026-hall-of-fame-inductees/"),
    # Trainer sources: used only where NRHA publishes no method. The third element marks the type.
    'dunning_steps': ("Al Dunning, Steps to the Stop (Horse & Rider)", "https://horseandrider.com/western-horse-training-tips/steps-stop-24767/", 'trainer'),
    'dunning_clinic': ("Tania Millen, Legendary Al Dunning Teaches Alberta Clinic (Horse Journals, September 11, 2023)", "https://www.horsejournals.com/riding-training/western/reining/legendary-al-dunning-teaches-alberta-clinic", 'trainer'),
    'deary': ("Casey Deary, Master Sliding Stops in Reining (Horse Illustrated, July 2020)", "https://www.horseillustrated.com/reining-sliding-stop", 'trainer'),
    'barkemeyer_walk': ("Brad Barkemeyer, Introduction to Sliding Stops: Walk (Horse&Rider OnDemand)", "https://horseandrider.com/videos/introduction-to-sliding-stops-walk", 'trainer'),
    'barkemeyer': ("Brad Barkemeyer, Introduction to Sliding Stops: Using the Fence (Horse&Rider OnDemand)", "https://horseandrider.com/?p=15066", 'trainer'),
    'lifeach': ("NRHA, Dan Huss and Duane Latimer Lifetime Achievement Award", "https://nrha.com/news/national-reining-horse-association-honors-dan-huss-and-duane-latimer-with-dale-wilkinson-lifetime-achievement-award/"),
}

CATS = {
    'sport': ("The Sport of Reining", "What reining is, where NRHA came from and how big the sport is."),
    'scoring': ("Scoring and Judging", "How a run is scored, how ties and reviews work, and who the judges are."),
    'penalties': ("Penalties, Zeros and No Scores", "What costs points, what scores a zero and what earns no score."),
    'maneuvers': ("The Maneuvers", "Spins, stops, rollbacks, circles, lead changes and the other maneuvers, as NRHA defines them."),
    'patterns': ("The NRHA Patterns", "Every NRHA pattern, 1 to 18 plus youth patterns A and B, with the rules that apply to all of them."),
    'equipment': ("Equipment and Attire", "Bits, hackamores, reins, attire and what the Handbook bans."),
    'classes': ("Classes, Divisions and Eligibility", "NRHA's competition categories, levels, age classes and eligibility rules."),
    'membership': ("NRHA Membership and Programs", "Membership types, Non Pro status, the Apprentice, Buy A Pro, nomination and Sire & Dam programs."),
    'events': ("Events and History", "Dates and firsts from NRHA's published milestones."),
    'records': ("Million-Dollar Records", "Riders, owners, sires and dams on NRHA's Million-Dollar Earners lists."),
    'riders': ("Riders and Trainers", "Leading riders and trainers, with each one's NRHA milestones, Hall of Fame status and earnings tiers."),
    'horses': ("Stallions, Mares and Champions", "Great sires, dams and champions, with their NRHA milestones, Hall of Fame years and earnings tiers."),
    'youth': ("Youth, Entry Level and Para-Reining", "Youth classes, Short Stirrup, Entry Level, Green Reiner and Para-Reining."),
}

QA = []


def q(cat, slug, question, short, paras, keys, label=None):
    """Register a question. `short` is the 120-160 character answer used as the meta description."""
    assert cat in CATS, cat
    QA.append(dict(cat=cat, slug=slug, question=question, short=short, paras=paras, keys=keys,
                   label=label or question.rstrip('?')))


def ordinal_list(items):
    items = list(items)
    if len(items) <= 2:
        return ' and '.join(items)
    return ', '.join(items[:-1]) + ', and ' + items[-1]
