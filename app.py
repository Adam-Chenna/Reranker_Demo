import streamlit as st
import requests
from dotenv import load_dotenv
import os


load_dotenv()

JINA_API_KEY = os.getenv("JINA_API_KEY")


st.set_page_config(page_title="Jina AI Reranker Demo")

st.title("Jina AI Reranker")

query = st.text_input("Enter your query")

documents = st.text_area(
    "Enter documents (one per line)",
    height=200
)


if st.button("Rerank Documents"):

    docs = [doc.strip() for doc in documents.split("\n") if doc.strip()]

    if not query or not docs:
        st.warning("Please enter query and documents.")
    else:

        # -----------------------------
        # API Request
        # -----------------------------
        url = "https://api.jina.ai/v1/rerank"

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {JINA_API_KEY}"
        }

        payload = {
            "model": "jina-reranker-v2-base-multilingual",
            "query": query,
            "documents": docs,
            "top_n": len(docs)
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload
        )

        
        # Response
        
        if response.status_code == 200:

            results = response.json()["results"]

            st.success("Reranking Complete")

            st.subheader("Ranked Results")

            for rank, item in enumerate(results, start=1):

                doc_index = item["index"]
                score = item["relevance_score"]

                st.markdown(f"Rank {rank}")
                st.write(f"Score: {score:.4f}")
                st.write(docs[doc_index])
                st.divider()

        else:
            st.error(" X API Error")
            st.write(response.text)