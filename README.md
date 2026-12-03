# MyTravelHelper

Vietnamese-first travel text analysis with free Hugging Face models running locally through Transformers. Streamlit provides review sentiment and aspects, travel request intent and entities, review topics, and public Hub model search. The app does not call paid inference services.

Live app: [mytravel-nlp-exercise-h.streamlit.app](https://mytravel-nlp-exercise-h.streamlit.app/). Verified on 3 December 2026 with all three real-model workflows on Streamlit Community Cloud.

## Run on Windows

Use Python 3.13 and install the pinned dependencies directly:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

The first analysis downloads public model weights into the Hugging Face cache. Later analyses reuse those files. No access token is needed. The app defaults to real CPU inference. For UI-only development, set `MYTRAVELHELPER_PROVIDER=fixture`; its results are labelled preview data.

## Verify

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The notebook at `notebooks/MyTravelHelper_Exercise_H.ipynb` documents model discovery, smoke tests, the application flows, and deployment. The separate Exercise A report is `Exercise_A_Report.pdf`, copied from the supplied PDF without modification.

## Configuration and limits

See `.env.example` for thresholds and provider settings. Defaults: 2,000 input characters and one resident model. This conservative limit reflects measured memory pressure; model stages run sequentially. All inference uses CPU. A first download can take several minutes; a warm run is faster. Scores are model outputs, not calibrated probabilities. Location entities are candidates, not verified venues, and the Vietnamese NER checkpoint's licence needs independent verification.

The deployment uses Python 3.12 and `MYTRAVELHELPER_PROFILE="cloud"` in Streamlit Community Cloud. The public code repository is [HVux-ux/mytravelhelper-exercise-h](https://github.com/HVux-ux/mytravelhelper-exercise-h).

Model caches, weights, secrets, virtual environments, and notebook checkpoints are excluded from Git. The original PDF folder is excluded; only the copy at the repository root is intended for submission.
