import streamlit as st

from poisson import poisson_predict
from montecarlo import montecarlo_predict
from timeline import timeline_predict
from utils import percent
from utils import parse_minutes


# ==============================
# CONFIG
# ==============================

st.set_page_config(
    page_title="Dự đoán bóng đá",
    page_icon="⚽",
    layout="wide"
)


# ==============================
# TITLE
# ==============================

st.title("⚽ Mô phỏng xác suất trận đấu bóng đá")

st.markdown(
    """
    Ứng dụng dự đoán xác suất trận đấu dựa trên:
    
    - Phân phối Poisson
    - Mô phỏng Monte Carlo
    - Phân tích thời điểm ghi bàn
    
    Phiên bản nghiên cứu học tập.
    """
)

st.divider()



# ==============================
# TEAM INPUT
# ==============================

col1, col2 = st.columns(2)



# ------------------------------
# HOME TEAM
# ------------------------------

with col1:

    st.subheader("🏠 Đội chủ nhà")


    home_name = st.text_input(
        "Tên đội bóng",
        value="Liverpool"
    )


    home_avg_goal = st.number_input(
        "Số bàn thắng trung bình / trận",
        min_value=0.0,
        max_value=10.0,
        value=2.1,
        step=0.1
    )


    home_avg_concede = st.number_input(
        "Số bàn thủng lưới trung bình / trận",
        min_value=0.0,
        max_value=10.0,
        value=1.0,
        step=0.1
    )


    home_goal_minutes = st.text_area(
        "Các phút ghi bàn trong những trận gần đây",
        value="12,25,38,61,75,82"
    )

    home_concede_minutes = st.text_area(
        "Các phút bị thủng lưới trong những trận gần đây",
        value="18,41,57,74,88"
    )

    home_first_goal = st.number_input(
        "Thời điểm ghi bàn đầu tiên trung bình",
        min_value=1,
        max_value=90,
        value=32
    )





# ------------------------------
# AWAY TEAM
# ------------------------------

with col2:

    st.subheader("✈️ Đội khách")


    away_name = st.text_input(
        "Tên đội bóng ",
        value="Arsenal"
    )


    away_avg_goal = st.number_input(
        "Số bàn thắng trung bình / trận ",
        min_value=0.0,
        max_value=10.0,
        value=1.5,
        step=0.1
    )


    away_avg_concede = st.number_input(
        "Số bàn thủng lưới trung bình / trận ",
        min_value=0.0,
        max_value=10.0,
        value=1.2,
        step=0.1
    )


    away_goal_minutes = st.text_area(
        "Các phút ghi bàn trong những trận gần đây ",
        value="18,42,66,78"
    )

    away_concede_minutes = st.text_area(
    "Các phút bị thủng lưới trong những trận gần đây",
    value="12,35,69,82"
    )

    away_first_goal = st.number_input(
        "Thời điểm ghi bàn đầu tiên trung bình ",
        min_value=1,
        max_value=90,
        value=45
    )


st.divider()





# ==============================
# LIVE MATCH INPUT
# ==============================

st.subheader("⏱ Trạng thái trận đấu hiện tại")


col3, col4, col5 = st.columns(3)



with col3:

    current_minute = st.slider(
        "Phút hiện tại",
        min_value=0,
        max_value=90,
        value=0
    )



with col4:

    home_score = st.number_input(
        f"Tỷ số {home_name}",
        min_value=0,
        value=0
    )



with col5:

    away_score = st.number_input(
        f"Tỷ số {away_name}",
        min_value=0,
        value=0
    )



st.divider()





# ==============================
# MODEL SETTINGS
# ==============================

st.subheader("⚙️ Cài đặt mô phỏng")


simulation = st.number_input(

    "Số lần mô phỏng Monte Carlo",

    min_value=1000,

    max_value=1000000,

    value=10000,

    step=1000

)





# ==============================
# BUTTON
# ==============================

if st.button(
    "🚀 Dự đoán trận đấu",
    use_container_width=True
):


    poisson_result = poisson_predict(

        home_avg_goal,

        home_avg_concede,

        away_avg_goal,

        away_avg_concede

    )


    lambda_home = poisson_result["lambda_home"]

    lambda_away = poisson_result["lambda_away"]



    monte_result = montecarlo_predict(

            lambda_home,

            lambda_away,

            simulation,

            home_avg_concede,

            away_avg_concede

    )



    home_timeline = timeline_predict(

        goal_minutes=home_goal_minutes,

        concede_minutes=away_concede_minutes,

        current_minute=current_minute,

        avg_goal=home_avg_goal

    )


    away_timeline = timeline_predict(

        goal_minutes=away_goal_minutes,

        concede_minutes=home_concede_minutes,

        current_minute=current_minute,

        avg_goal=away_avg_goal

    )



    st.success(
        "Đã hoàn thành dự đoán!"
    )


    st.divider()



    # ==============================
    # EXPECTED GOAL
    # ==============================

    st.subheader(
        "⚽ Số bàn thắng kỳ vọng"
    )


    col1,col2 = st.columns(2)


    with col1:

        st.metric(

            "Bàn thắng kỳ vọng đội nhà",

            round(lambda_home,2)

        )



    with col2:

        st.metric(

            "Bàn thắng kỳ vọng đội khách",

            round(lambda_away,2)

        )




    # ==============================
    # RESULT PROBABILITY
    # ==============================


    st.subheader(
        "🏆 Xác suất kết quả trận đấu"
    )


    result = monte_result["result"]


    col1,col2,col3 = st.columns(3)


    with col1:

        st.metric(

            home_name,

            percent(
                result["home_win"]
            )

        )


    with col2:

        st.metric(

            "Hòa",

            percent(
                result["draw"]
            )

        )


    with col3:

        st.metric(

            away_name,

            percent(
                result["away_win"]
            )

        )





    # ==============================
    # SCORE
    # ==============================

    st.subheader(
        "🎯 Tỷ số có khả năng xảy ra nhất"
    )


    for score in monte_result["score_distribution"]:

        st.write(

            score["score"],

            percent(
                score["probability"]
            )

        )





    # ==============================
    # GOAL MARKET
    # ==============================

    st.subheader(
        "📊 Các chỉ số bàn thắng"
    )


    col1,col2 = st.columns(2)



    with col1:

        st.metric(

            "Tài 2.5 bàn",

            percent(
                monte_result["over_2_5"]
            )

        )



    with col2:

        st.metric(

            "Cả hai đội ghi bàn",

            percent(
                monte_result["BTTS"]
            )

        )





    # ==============================
    # TIMELINE
    # ==============================

    st.subheader(
        "⏱ Phân bố thời điểm ghi bàn"
    )


    st.write("Phân bố ghi bàn đội chủ nhà")
    st.json(home_timeline["attack_distribution"])

    st.write("Phân bố đội khách bị thủng lưới")
    st.json(home_timeline["defense_distribution"])

    st.write("Xác suất ghi bàn sau khi kết hợp")
    st.json(home_timeline["combined_distribution"])


#    st.write(
#        "Khả năng đội chủ nhà ghi bàn sau phút hiện tại:"
#    )


#    st.metric(

#        "Xác suất",

#        percent(
#            home_timeline[
#                "goal_after_current_probability"
#            ]
#       )

#    )



    st.write("Phân bố ghi bàn đội khách")
    st.json(away_timeline["attack_distribution"])

    st.write("Phân bố đội chủ nhà bị thủng lưới")
    st.json(away_timeline["defense_distribution"])

    st.write("Xác suất ghi bàn sau khi kết hợp")
    st.json(away_timeline["combined_distribution"])