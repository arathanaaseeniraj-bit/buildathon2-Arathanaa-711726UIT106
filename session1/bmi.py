import streamlit as st
st.set_page_config(page_title="BMI Calculator", page_icon="🩺")
st.title("BMI CALCULATOR")
st.write("Find out your Body Mass Index in seconds.")
name = st.text_input("Your name")
coll, col2 = st.columns(2)
height_cm = coll.number_input("Height (cm)",min_value=100, max_value=250,value=170)
weight_kg = col2.number_input("Weight (kg)",min_value=20, max_value=200,value=65)
if st.button("Calculate my BMI"):
    bmi = weight_kg/(height_cm/100) ** 2
    
    if bmi < 18.5:
        category, tip = "Underweight", "Add healthy calories: nuts, milk, eggs."
        st.warning(f"{name}, your BMI is {bmi:.1f}: {category}")
    elif bmi < 25:
        category, tip = "Normal", "Great! Keep up the activity and balanced food."
        st.success(f"{name}, your BMI is {bmi:.1f}: {category}")
        flowers = "".join(
         f'<div class="blossom" style="left:{(i * 13) % 95}%; animation-delay:{(i * 0.15):.2f}s;">{["🌸","🌺","🌼","🌷"][i % 4]}</div>'
         for i in range(25)
        )
        st.markdown("""
        <style>
        @keyframes fall {
            0% { transform: translateY(-10vh) rotate(0deg); opacity: 1; }
            100% { transform: translateY(100vh) rotate(360deg); opacity: 0; }
        }
        .blossom {
            position: fixed;
            top: 0;
            font-size: 28px;
            animation: fall 4s linear forwards;
            pointer-events: none;
            z-index: 9999;
        }
        </style>
        """ + flowers, unsafe_allow_html=True)     
    elif bmi < 30:
        category, tip = "Overweight", "Try a 30-minute walk every day."
        st.warning(f"{name}, your BMI is {bmi:.1f}: {category}")
    else:
        category, tip = "Obese", "Talk to a doctor about a healthy plan."
        st.error(f"{name}, your BMI is {bmi:.1f}: {category}")
    m1, m2 = st.columns(2)
    m1.metric("BMI", f"{bmi:.1f}")
    m2.metric("Category", category)
    st.info(f"💡 Tip: {tip}")
with st.sidebar:
    st.header("BMI ranges")
    st.table({"Category": ["Underweight", "Normal", "Overweight", "Obese"],
              "BMI": ["< 18.5", "18.5 – 24.9", "25 – 29.9", "30+"]})