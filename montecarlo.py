import numpy as np
from collections import Counter


np.random.seed(42)



# =====================================
# Simulate Matches
# =====================================

# =====================================
# Adjust Lambda Using Concede Data
# =====================================

def adjust_lambda_by_concede(

        lambda_value,

        opponent_concede,

        league_avg=1.5,

        weight=0.3

):

    """
    Adjust expected goal using opponent defense

    weight:
        mức ảnh hưởng của thủng lưới

    """


    concede_ratio = (

        opponent_concede /

        league_avg

    )


    factor = (

        1

        +

        weight *

        (concede_ratio - 1)

    )


    return lambda_value * factor

def simulate_matches(

        lambda_home,

        lambda_away,

        simulations=100000

):

    """
    Generate random football matches

    Using:

        Home Goals ~ Poisson(lambda_home)

        Away Goals ~ Poisson(lambda_away)

    """


    home_goals = np.random.poisson(

        lambda_home,

        simulations

    )


    away_goals = np.random.poisson(

        lambda_away,

        simulations

    )


    return (

        home_goals,

        away_goals

    )




# =====================================
# Calculate Win Draw Lose
# =====================================

def calculate_match_result(

        home_goals,

        away_goals

):


    home_win = np.sum(

        home_goals > away_goals

    )


    draw = np.sum(

        home_goals == away_goals

    )


    away_win = np.sum(

        home_goals < away_goals

    )


    total = len(home_goals)


    return {


        "home_win":

            home_win / total,


        "draw":

            draw / total,


        "away_win":

            away_win / total

    }





# =====================================
# Score Distribution
# =====================================

def score_distribution(

        home_goals,

        away_goals,

        top=5

):


    scores = list(zip(

        home_goals,

        away_goals

    ))


    counter = Counter(scores)


    most_common = counter.most_common(top)


    result=[]


    total=len(scores)


    for score,count in most_common:


        result.append({

            "score":

                f"{score[0]}-{score[1]}",


            "probability":

                count / total

        })


    return result





# =====================================
# Over Under
# =====================================

def calculate_over_under(

        home_goals,

        away_goals,

        line=2.5

):


    total_goals = (

        home_goals

        +

        away_goals

    )


    over = np.sum(

        total_goals > line

    )


    under = np.sum(

        total_goals <= line

    )


    total=len(total_goals)


    return {


        "over":

            over / total,


        "under":

            under / total

    }





# =====================================
# Both Team Score
# =====================================

def calculate_btts(

        home_goals,

        away_goals

):


    btts=np.sum(

        (home_goals > 0)

        &

        (away_goals > 0)

    )


    return btts / len(home_goals)





# =====================================
# Full Monte Carlo Model
# =====================================

def montecarlo_predict(

        lambda_home,

        lambda_away,

        simulations=100000,

        home_avg_concede=None,

        away_avg_concede=None

):


    # ==========================
    # Use concede data
    # ==========================


    if away_avg_concede is not None:


        lambda_home = adjust_lambda_by_concede(

            lambda_home,

            away_avg_concede

        )



    if home_avg_concede is not None:


        lambda_away = adjust_lambda_by_concede(

            lambda_away,

            home_avg_concede

        )



    home_goals, away_goals = simulate_matches(

        lambda_home,

        lambda_away,

        simulations

    )


    result = calculate_match_result(

        home_goals,

        away_goals

    )


    scores = score_distribution(

        home_goals,

        away_goals

    )


    over_under = calculate_over_under(

        home_goals,

        away_goals

    )


    btts = calculate_btts(

        home_goals,

        away_goals

    )



    return {


        "simulation":

            simulations,


        "lambda_home":

            lambda_home,


        "lambda_away":

            lambda_away,


        "result":

            result,


        "score_distribution":

            scores,


        "over_2_5":

            over_under["over"],


        "under_2_5":

            over_under["under"],


        "BTTS":

            btts

    }