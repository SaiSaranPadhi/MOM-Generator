import streamlit as st
from langchain_community.llms import Ollama
import whisper
import tempfile

st.set_page_config(page_title="MoM Generator", layout="centered")
st.title("AI Meeting Minutes Generator")

llm = Ollama(model="llama3")

option = st.radio("Choose input type:", ["Upload Transcript (.txt)", "Upload Audio"])

transcript = ""

# ---- TEXT INPUT ----
if option == "Upload Transcript (.txt)":
    uploaded_file = st.file_uploader("Upload transcript file", type=["txt"])
    
    if uploaded_file:
        transcript = uploaded_file.read().decode("utf-8")

# ---- AUDIO INPUT ----
elif option == "Upload Audio":
    audio_file = st.file_uploader("Upload audio file", type=["mp3", "wav", "m4a"])

    if audio_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
            tmp.write(audio_file.read())
            temp_audio_path = tmp.name

        st.audio(temp_audio_path)

        with st.spinner("Transcribing audio..."):
            model = whisper.load_model("base")
            result = model.transcribe(temp_audio_path)
            transcript = result["text"]

# ---- SHOW TRANSCRIPT ----
if transcript:
    st.text_area("Transcript", transcript, height=200)

    prompt = f"""
    Generate clean Minutes of Meeting in this format:

    ## Summary
    ## Key Discussion Points
    ## Decisions Made
    ## Action Items (with owner and deadline if possible)

    Transcript:
    {transcript}
    """

    if st.button("Generate MoM"):
        with st.spinner("Generating Minutes of Meeting..."):
            result = llm.invoke(prompt)

        st.markdown(result)

        st.download_button(
            label="Download MoM",
            data=result,
            file_name="meeting_minutes.txt",
            mime="text/plain"
        )