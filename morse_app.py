import streamlit as st

# Morse Code Dictionary (Pattern တွေ သတ်မှတ်ခြင်း)
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----', ' ': '/'
}

# Inverse Dictionary for Decoding (ပြန်ပြောင်းဖို့အတွက်)
REVERSE_DICT = {value: key for key, value in MORSE_CODE_DICT.items()}

# UI Design
st.set_page_config(page_title="Morse Secret Translator", page_icon="📟")

st.title("📟 Morse Code Secret Agent")
st.write("သူငယ်ချင်းတွေနဲ့ လျှို့ဝှက်စာပို့ဖို့ Morse Code ပြောင်းကြမယ်!")

# CSS နဲ့ Design လှလှလေးလုပ်မယ်
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: #00ff00; }
    .stTextInput input { color: #00ff00 !important; }
    </style>
    """, unsafe_allow_html=True)

# Tabs ခွဲလိုက်မယ် (Encode နဲ့ Decode)
tab1, tab2 = st.tabs(["Text ➡️ Morse", "Morse ➡️ Text"])

with tab1:
    user_text = st.text_input("စာသားရိုက်ပါ (ဥပမာ- HELLO NASA):").upper()
    if user_text:
        encoded_text = " ".join([MORSE_CODE_DICT.get(char, '') for char in user_text])
        st.code(encoded_text, language=None)
        st.success("ဒါက မင်းရဲ့ လျှို့ဝှက်ကုဒ်ပဲ!")

with tab2:
    user_morse = st.text_input("Morse Code ရိုက်ပါ (ဥပမာ- ... --- ...):")
    if user_morse:
        try:
            decoded_text = "".join([REVERSE_DICT.get(code, '?') for code in user_morse.split()])
            st.write(f"### ထွက်လာတဲ့စာသား: **{decoded_text}**")
        except:
            st.error("Morse Code ပုံစံ မှားနေတယ်နော်။")

st.info("💡 Hint: စာလုံးတစ်လုံးနဲ့ တစ်လုံးကြားမှာ Space ခြားပေးပါ၊ စာကြောင်းအသစ်အတွက် '/' သုံးပါ။")
