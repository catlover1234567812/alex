import streamlit as st

if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "login" not in st.session_state:
    st.session_state.login = False
if not st.session_state.login:
    st.title("snap point")
    st.subheader("test your limits")
    st.write("A skill game")
    email = st.text_input("please enter your email address")
    password = st.text_input("password")
    if st.button('login'):
            if password == '2345':
                st.write('hello')
            else:
                st.write('please re-enter your password,')
                st.session_state.attempts = 1




game = st.selectbox (
        label= 'select your game',
        options = ['Emma','Alex','kahu','linda'])

mood =st.radio(
    label= 'how are you feeling today?',
    options = ["happy","sad","sus","weird"]
)
minute = st.slider(
    label= 'please enter your minute',
    min_value = 0,
    max_value = 60
   
)

if st.button("create my study plan"):
    if game == "Emma":
        task = "flick point"
    elif game == "flick point":
        task = "flick point"
    elif game == "kahu":
        task = "flick point"
    elif game == "linda":
        task = "flick point"

    if mood == "happy":
        tip = "happy"
    if mood == "sad":
        tip = "sad"
    if mood == "sus":
            tip = "sus"
    st.write ("Thanks for listening")
