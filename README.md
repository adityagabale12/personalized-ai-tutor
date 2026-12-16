# Personalized AI Tutor

Turn a PDF into a study session. Ask a question about your notes, take a quiz, then use the topics you missed to decide what to review next.

**Python · Streamlit · LangChain · FAISS · SQLite**

![Tutor home screen with a demo learner and study progress cards](docs/preview.jpg)

## Try a study session

Use Python 3.11 in a virtual environment. Run these commands from a terminal.

```bash
git clone https://github.com/adityagabale12/-Personalized-AI-Tutor-with-Adaptive-Learning-Knowledge-Gap-Detection-.git ai-tutor
cd ai-tutor
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell users can activate with .\.venv\Scripts\Activate.ps1 instead
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

1. Create a local learner profile with sample details. Open **Upload PDF** and add a short, text-based chapter you know well.
2. Select the document and open **Q&A & Learn**. Ask a question whose answer you can check in the original chapter.
3. Open **Take Quiz**, submit your answers and check **Knowledge Gaps**. Compare the flagged topics with the questions you missed.

The first use of the models needs an internet connection for downloads. Inference runs locally on CPU.

## How it works

| Stage | Implementation |
| --- | --- |
| [Index the PDF](core/rag_pipeline.py) | Split text into overlapping passages, embed them with BAAI/bge-small-en-v1.5 and store normalized vectors in FAISS. |
| [Answer a question](core/qa_engine.py) | Retrieve diverse passages and rank sentences with TF-IDF. A FLAN-T5 rewrite can be used when it passes a grounding check. |
| [Find gaps](core/gap_detector.py) | Group quiz errors by topic. A separate signal uses confidence from prior interactions. |
| [Plan a review](core/recommender.py) | Use saved progress and gap scores to suggest what to study next. |

A low-confidence answer can mean the PDF lacks information. Check the original pages before interpreting the score as a gap in the learner's knowledge. The grounding check cannot guarantee factual accuracy.

## Check the scoring logic

```bash
python -m unittest discover -s tests -v
```

[Four tests](tests/test_gaps.py) cover zero, missing and high confidence plus per-topic quiz scoring. They run without downloading model weights and do not measure answer quality.

## Local use

Profiles share a local document collection. Use your own trusted PDFs and indexes. The name and email fields select a profile without authenticating the user. Keep this app local. SQLite records, uploaded PDFs and generated indexes live under `data/` and are ignored by Git.
