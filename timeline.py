import numpy as np


# =========================================
# Convert input string to minutes list
# =========================================

def parse_goal_minutes(data):

    if isinstance(data, list):
        return data

    try:

        minutes = [

            int(x.strip())

            for x in data.split(",")

            if x.strip() != ""

        ]

        return minutes

    except:

        return []


# =========================================
# Divide Match Time
# =========================================

def create_time_bins():

    return [

        (0,15),

        (15,30),

        (30,45),

        (45,60),

        (60,75),

        (75,90)

    ]


# =========================================
# Goal Distribution
# =========================================

def goal_time_distribution(goal_minutes):

    bins = create_time_bins()

    count = [0 for _ in bins]

    total_goal = len(goal_minutes)

    periods = [

        "0-15",

        "15-30",

        "30-45",

        "45-60",

        "60-75",

        "75-90"

    ]

    if total_goal == 0:

        return {

            period:0

            for period in periods

        }

    for minute in goal_minutes:

        for i,(start,end) in enumerate(bins):

            if start <= minute < end:

                count[i]+=1

                break

    result={}

    for i,period in enumerate(periods):

        result[period]=count[i]/total_goal

    return result


# =========================================
# Normalize Distribution
# =========================================

def normalize_distribution(distribution):

    total = sum(distribution.values())

    if total == 0:

        return distribution

    return {

        key:value/total

        for key,value in distribution.items()

    }


# =========================================
# Combine Attack + Defense
# =========================================

def combine_distribution(

        attack,

        defense,

        attack_weight=0.6,

        defense_weight=0.4

):

    result={}

    for period in attack:

        result[period]=(

            attack_weight*attack[period]

            +

            defense_weight*defense[period]

        )

    return normalize_distribution(result)


# =========================================
# Probability Goal Remaining
# =========================================

def probability_remaining_goal(

        combined_distribution,

        current_minute

):

    mapping={

        "0-15":15,

        "15-30":30,

        "30-45":45,

        "45-60":60,

        "60-75":75,

        "75-90":90

    }

    probability=0

    for period,value in combined_distribution.items():

        if mapping[period]>current_minute:

            probability+=value

    return probability


# =========================================
# Expected Remaining Goal
# =========================================

def expected_remaining_goal(

        avg_goal,

        current_minute

):

    remaining_time=90-current_minute

    rate=avg_goal/90

    return rate*remaining_time


# =========================================
# Full Timeline Model
# =========================================

def timeline_predict(

        goal_minutes,

        concede_minutes,

        current_minute=0,

        avg_goal=1.5

):

    goal_minutes=parse_goal_minutes(goal_minutes)

    concede_minutes=parse_goal_minutes(concede_minutes)


    attack_distribution=goal_time_distribution(

        goal_minutes

    )


    defense_distribution=goal_time_distribution(

        concede_minutes

    )


    combined_distribution=combine_distribution(

        attack_distribution,

        defense_distribution

    )


    remaining_probability=probability_remaining_goal(

        combined_distribution,

        current_minute

    )


    remaining_xgoal=expected_remaining_goal(

        avg_goal,

        current_minute

    )


    return{

        "attack_distribution":

            attack_distribution,

        "defense_distribution":

            defense_distribution,

        "combined_distribution":

            combined_distribution,

        "goal_after_current_probability":

            remaining_probability,

        "remaining_xgoal":

            remaining_xgoal

    }