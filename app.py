import streamlit as st
import pickle

# Load saved files
model = pickle.load(open("emotion_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
emotion_action_map = pickle.load(open("emotion_action_mapping.pkl", "rb"))

st.set_page_config(page_title="Emotion Aware Study Assistant")

st.title("🎓 Emotion Aware Study Assistant")
st.write("This system detects your emotion and suggests a personalized study action.")

user_input = st.text_area("✍️ How are you feeling today?")

if st.button("Analyze Emotion"):

    if user_input.strip() != "":
        # Clean text same way as training
        import re
        from nltk.corpus import stopwords
        import nltk
        nltk.download('stopwords')

        stop_words = set(stopwords.words('english'))

        def clean_text(text):
            text = text.lower()
            text = re.sub(r'[^a-zA-Z ]', '', text)
            words = text.split()
            words = [word for word in words if word not in stop_words]
            return " ".join(words)

        cleaned = clean_text(user_input)
        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]

        st.subheader("🧠 Detected Emotion:")
        st.success(prediction)

        # Get suggestion from dataset mapping
        suggestion = emotion_action_map.get(prediction, "Stay focused and keep studying!")

        st.subheader("📚 Suggested Study Action:")
        st.info(suggestion)

    else:
        st.warning("Please enter your feelings first.")