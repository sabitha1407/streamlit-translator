import streamlit as st
from deep_translator import GoogleTranslator

# 1. Page Configuration
st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="centered")

st.title("🌐 Language Translation Tool")
st.write("Translate text instantly using the Google Translate API backend.")

# 2. Supported Languages Dictionary
LANGUAGES = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Chinese (Simplified)": "zh-CN",
    "Arabic": "ar",
    "Russian": "ru",
    "Japanese": "ja",
    "Portuguese": "pt",
    "Italian": "it"
}

# 3. UI Layout for Language Dropdowns
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("From (Source Language):", ["Auto Detect"] + list(LANGUAGES.keys()))

with col2:
    target_lang = st.selectbox("To (Target Language):", list(LANGUAGES.keys()), index=1) # Defaults to Spanish

# 4. Text Input Box
text_to_translate = st.text_area("Enter Text:", placeholder="Type your text here...", height=150)

# Map human-readable names to ISO codes
src_code = "auto" if source_lang == "Auto Detect" else LANGUAGES[source_lang]
tgt_code = LANGUAGES[target_lang]

# Initialize a session state variable to store translation results across app refreshes
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

# 5. Translation Logic Button
if st.button("Translate", type="primary"):
    if text_to_translate.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        with st.spinner("Translating..."):
            try:
                # Call the translation API
                result = GoogleTranslator(source=src_code, target=tgt_code).translate(text_to_translate)
                st.session_state.translated_text = result
            except Exception as e:
                st.error(f"Translation failed: {str(e)}")

# 6. Display Output and Usability Features (Copy / Text-To-Speech)
if st.session_state.translated_text:
    st.subheader("Translation:")
    st.success(st.session_state.translated_text)
    
    # Optional Usability Features
    col_util1, col_util2 = st.columns(2)
    
    with col_util1:
        # Built-in Copy Feature
        st.write("📋 **Copy Text:**")
        st.code(st.session_state.translated_text, language=None)
        st.caption("Click the copy icon in the top right corner of the box above.")
        
    with col_util2:
        # Web-Safe Text-To-Speech Audio Generation
        st.write("🔊 **Listen to Translation:**")
        try:
            from gtts import gTTS
            import io
            
            # Generate speech audio data entirely in memory
            tts = gTTS(text=st.session_state.translated_text, lang=tgt_code)
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)
            
            # Stream the audio data directly to the user's web browser player
            st.audio(fp, format="audio/mp3")
        except ImportError:
            st.info("To enable audio playback, add `gTTS` to your requirements.txt file.")
        except Exception:
            st.error("Audio generation is unsupported for this language variation.")
