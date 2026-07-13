import json
from datetime import datetime



# =====================================
# Parse Goal Minutes
# =====================================

def parse_minutes(data):
    """
    Convert input:

    "12,25,60,78"

    to:

    [12,25,60,78]

    """

    if isinstance(data, list):
        return data


    if data is None:
        return []


    try:

        minutes = [
            int(x.strip())
            for x in data.split(",")
            if x.strip()
        ]


        # Remove invalid minutes

        minutes = [
            x for x in minutes
            if 0 < x <= 90
        ]


        return minutes


    except:

        return []





# =====================================
# Parse Score
# =====================================

def parse_score(score):

    """
    Convert:

    "2-1"

    to:

    home = 2
    away = 1

    """

    try:

        home, away = score.split("-")


        return (
            int(home),
            int(away)
        )


    except:

        return (
            0,
            0
        )





# =====================================
# Percentage Format
# =====================================

def percent(value, decimal=1):

    """
    Convert:

    0.532

    to:

    53.2%

    """


    return (
        f"{value*100:.{decimal}f}%"
    )





# =====================================
# Validate Team Data
# =====================================

def validate_team_data(

        avg_goal,

        avg_concede,

):

    """
    Check input value

    """


    if avg_goal < 0:

        return False


    if avg_concede < 0:

        return False


    return True





# =====================================
# Clamp Value
# =====================================

def clamp(

        value,

        minimum,

        maximum

):

    """
    Limit value range

    """

    return max(

        minimum,

        min(
            value,
            maximum
        )

    )





# =====================================
# Convert Dictionary Result
# =====================================

def clean_result(data):

    """
    Convert numpy values
    into normal python values

    Useful before saving JSON

    """


    if isinstance(data, dict):

        return {

            key:
            clean_result(value)

            for key,value in data.items()

        }


    elif isinstance(data, list):

        return [

            clean_result(x)

            for x in data

        ]


    elif hasattr(data, "item"):

        return data.item()


    else:

        return data





# =====================================
# Create Match Summary
# =====================================

def create_match_summary(

        home_team,

        away_team,

        home_score,

        away_score,

        minute

):


    return {

        "home_team":
            home_team,


        "away_team":
            away_team,


        "score":

            f"{home_score}-{away_score}",


        "minute":

            minute,


        "time":

            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

    }





# =====================================
# Save Prediction History
# =====================================

def save_prediction(

        data,

        filename="history.json"

):


    data = clean_result(data)


    try:

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as f:

            history = json.load(f)


    except:

        history = []



    history.append(data)



    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            history,

            f,

            indent=4,

            ensure_ascii=False

        )





# =====================================
# Load History
# =====================================

def load_history(

        filename="history.json"

):


    try:

        with open(

            filename,

            "r",

            encoding="utf-8"

        ) as f:


            return json.load(f)


    except:


        return []





# =====================================
# Generate Time Period
# =====================================

def generate_time_period():

    """
    Used by timeline.py

    """

    return [

        "0-15",

        "15-30",

        "30-45",

        "45-60",

        "60-75",

        "75-90"

    ]