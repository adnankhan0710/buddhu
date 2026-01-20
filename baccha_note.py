import streamlit as st

# Set page config for a cute theme
st.set_page_config(page_title="For My Baccha 💖", page_icon="🌸", layout="centered")

# Custom CSS for pink background and black text
st.markdown("""
    <style>
    body {
        background-color: #ffb6c1;  /* Pink background */
        color: #000000;  /* Black text */
        font-family: 'Comic Sans MS', cursive, sans-serif;
    }
    .title {
        text-align: center;
        font-size: 2.5em;
        color: #000000;  /* Black title */
    }
    .note {
        text-align: center;
        font-size: 1.5em;
        background-color: #fff0f5;  /* Light pink note box */
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #ff69b4;
        margin: 20px;
        color: #000000;  /* Black text in note */
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown('<h1 class="title">A Lovely Note for My Baccha 🌸💕</h1>', unsafe_allow_html=True)

# Personalized note (customize this text)
note = """
Hey Baccha! 💖

Thank you BUddhu for coming in my life. Meko nhi pta tha koi itni jaldi bhi special ban sakti hai aur itni prior bhi.
Meko wo har cheej accha lagta hai jo tere andar hai. Idk ki maine teko kitni baar cute bola hai but ye pata hai mai
jab taak tere sath hu humesa bolunga. And thank you mere life me unexpected aane ke liye aur itna special banne ke liye.
Aur bhut kuch hai bolne ke liye but smjh nhi aa rha kya bolu 😁.
Meri Pyaari BUddhu Baccha 💗🙈

Forever yours,  
[Sir Ji]
"""

# Display the note
st.markdown(f'<div class="note">{note}</div>', unsafe_allow_html=True)

# Add cute elements
st.balloons()  # Fun animation
st.write("💕 Send this with a virtual hug! 💕")