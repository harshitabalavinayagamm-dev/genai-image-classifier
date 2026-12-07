
import base64
import streamlit as st
from groq import Groq

st.title("Random Image Classifier")

key = st.sidebar.text_input(
    "Enter your Groq API key",
    type="password"
)

img = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if img and key:

    st.image(img, width=200)

    url = f"data:{img.type};base64,{base64.b64encode(img.getvalue()).decode()}"

    client = Groq(api_key=key)

    with st.spinner("AI is analyzing your image..."):

        chat = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": url
                            }
                        },
                        {
                            "type": "text",
                            "text": "What is inside this image? Describe it in 3 lines."
                        }
                    ]
                }
            ]
        )

    st.success(
        f"AI says: {chat.choices[0].message.content}"
    )
