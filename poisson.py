import math
import numpy as np



# =====================================
# Poisson Probability
# =====================================

def poisson_probability(lam, goals):

    return (
        math.exp(-lam)
        *
        (lam ** goals)
        /
        math.factorial(goals)
    )



# =====================================
# Calculate Lambda With Concede Factor
# =====================================

def calculate_lambda(

        home_avg_goal,
        home_avg_concede,

        away_avg_goal,
        away_avg_concede,

        league_avg_goal=1.5

):


    # sức mạnh tấn công

    home_attack = (
        home_avg_goal /
        league_avg_goal
    )


    away_attack = (
        away_avg_goal /
        league_avg_goal
    )


    # độ yếu hàng thủ

    home_defense = (
        home_avg_concede /
        league_avg_goal
    )


    away_defense = (
        away_avg_concede /
        league_avg_goal
    )



    # thêm hệ số thủng lưới

    home_concede_factor = (
        1
        +
        (
            away_avg_concede
            -
            league_avg_goal
        )
        /
        league_avg_goal
    )


    away_concede_factor = (
        1
        +
        (
            home_avg_concede
            -
            league_avg_goal
        )
        /
        league_avg_goal
    )



    lambda_home = (

        league_avg_goal

        *

        home_attack

        *

        away_defense

        *

        home_concede_factor

    )



    lambda_away = (

        league_avg_goal

        *

        away_attack

        *

        home_defense

        *

        away_concede_factor

    )


    return (

        max(lambda_home,0.05),

        max(lambda_away,0.05)

    )




# =====================================
# Score Matrix
# =====================================

def score_matrix(

        lambda_home,

        lambda_away,

        max_goal=7

):


    matrix=np.zeros(
        (
            max_goal,
            max_goal
        )
    )


    for h in range(max_goal):

        for a in range(max_goal):

            matrix[h][a]=(

                poisson_probability(
                    lambda_home,
                    h
                )

                *

                poisson_probability(
                    lambda_away,
                    a
                )

            )


    return matrix




# =====================================
# Result Probability
# =====================================

def calculate_result_probability(matrix):


    home_win=0
    draw=0
    away_win=0


    size=matrix.shape[0]


    for h in range(size):

        for a in range(size):

            p=matrix[h][a]


            if h>a:

                home_win+=p


            elif h==a:

                draw+=p


            else:

                away_win+=p



    total=(

        home_win
        +
        draw
        +
        away_win

    )


    return {


        "home_win":
            home_win/total,


        "draw":
            draw/total,


        "away_win":
            away_win/total

    }



# =====================================
# Most Likely Score
# =====================================

def most_likely_score(matrix):


    index=np.unravel_index(

        np.argmax(matrix),

        matrix.shape

    )


    return {


        "score":
            f"{index[0]}-{index[1]}",


        "probability":
            matrix[index]

    }



# =====================================
# Over Under
# =====================================

def over_under(matrix,line=2.5):


    over=0
    under=0


    size=matrix.shape[0]


    for h in range(size):

        for a in range(size):

            if h+a>line:

                over+=matrix[h][a]

            else:

                under+=matrix[h][a]


    return {

        "over":over,

        "under":under

    }



# =====================================
# BTTS
# =====================================

def both_team_score(matrix):


    btts=0


    size=matrix.shape[0]


    for h in range(1,size):

        for a in range(1,size):

            btts+=matrix[h][a]


    return btts




# =====================================
# FULL MODEL
# =====================================

def poisson_predict(

        home_avg_goal,

        home_avg_concede,

        away_avg_goal,

        away_avg_concede

):


    lambda_home,lambda_away = calculate_lambda(

        home_avg_goal,

        home_avg_concede,

        away_avg_goal,

        away_avg_concede

    )


    matrix=score_matrix(

        lambda_home,

        lambda_away

    )


    return {


        "lambda_home":
            lambda_home,


        "lambda_away":
            lambda_away,


        "result":
            calculate_result_probability(matrix),


        "most_likely_score":
            most_likely_score(matrix),


        "over_2_5":
            over_under(matrix)["over"],


        "under_2_5":
            over_under(matrix)["under"],


        "BTTS":
            both_team_score(matrix),


        "matrix":
            matrix

    }