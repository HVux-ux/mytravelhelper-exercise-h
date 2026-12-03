"""Create the Exercise H notebook; execute it separately with nbclient."""

from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "MyTravelHelper_Exercise_H.ipynb"


def md(value):
    return nbf.v4.new_markdown_cell(value)


def code(value):
    return nbf.v4.new_code_cell(value)


cells = [
    md("""# MyTravelHelper — Exercise H

**Purpose.** Build a Vietnamese-first travel text assistant using public Hugging Face models run locally on CPU with `transformers`, and present the results in Streamlit.

**Requirements.** The three NLP workflows are review sentiment with aspect evidence; travel-request intent and entity/slot extraction; and multi-label review topics. The fourth advanced task is deployment on free Streamlit Community Cloud. Exercise A is submitted separately as `Exercise_A_Report.pdf`. No paid inference, credit purchase, or Hugging Face token is required for public models.
"""),
    md("""## 1. Architecture and requirement traceability

```mermaid
flowchart LR
  A[Streamlit forms] --> B[Input validation]
  B --> C[Analysis service]
  C --> D[Lazy model registry]
  D --> E[Local CPU Transformers pipelines]
  C --> F[Clause and temporal parsing]
  E --> G[Structured results]
  F --> G
  G --> H[Evidence and uncertainty in UI]
```

| Exercise H requirement | Evidence below |
| --- | --- |
| Objectives, architecture, setup | Sections 1–2 |
| Model discovery and descriptions | Sections 3–4 |
| Individual model tests | Section 5 |
| Three advanced NLP features | Sections 6–8 |
| Streamlit UI and functional tests | Sections 9–10 |
| Free deployment and URL | Section 11 |
"""),
    md("""## 2. Environment setup and model cache

Use Python 3.13 locally. On Windows, run `python -m pip install -r requirements.txt`, then `python -m streamlit run streamlit_app.py`. The requirements include the CPU PyTorch index, `transformers`, `huggingface_hub`, and `streamlit`. The first pipeline call downloads public weights into the Hugging Face cache outside the repository; later calls reuse them. This notebook keeps one model resident at a time, matching the app's memory-conscious default.
"""),
    code("""import os, sys, json, platform, time
from pathlib import Path
ROOT = Path.cwd()
if not (ROOT / 'streamlit_app.py').exists(): ROOT = Path.cwd().parent
sys.path.insert(0, str(ROOT / 'src'))
os.environ['MYTRAVELHELPER_PROVIDER'] = 'real'
os.environ['MYTRAVELHELPER_MAX_LOADED_MODELS'] = '1'
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
import torch, transformers, huggingface_hub, streamlit
print({'python': platform.python_version(), 'torch': torch.__version__, 'transformers': transformers.__version__, 'hub': huggingface_hub.__version__, 'streamlit': streamlit.__version__, 'device': 'CPU'})
"""),
    md("""## 3. Discover models with `HfApi.list_models`

The call below demonstrates `search`, `pipeline_tag`, `sort`, and `limit`. Public search requires no access token. Candidate metadata must be checked against model cards, size, language, licence, and actual CPU smoke results before selection.
"""),
    code("""from mytravelhelper.models.hub_search import search_models
try:
    candidates = search_models(search='vietnamese', pipeline_tag='text-classification', sort='downloads', limit=5)
    print(json.dumps(candidates, ensure_ascii=False, indent=2))
except Exception as exc:
    print('Hub search unavailable during this execution:', type(exc).__name__)
"""),
    md("""## 4. Selected local models

| Model | Task | Language | Approximate weights | Selection note |
| --- | --- | --- | --- | --- |
| `sanvo/vietnamese-sentiment-phobert` | Text classification | Vietnamese | Base-size PhoBERT | Three-way sentiment; travel-domain quality must be checked |
| `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` | Zero-shot classification | Multilingual including Vietnamese | Base-size mDeBERTa | One model ranks aspect, intent, and topic labels |
| `NlpHUST/ner-vietnamese-electra-base` | Token classification | Vietnamese | Base-size ELECTRA | Location and other named spans; licence on card remains unverified |

Model sizes, language support, and licence information are explained in the separate Exercise A report. Scores below are raw model scores, not calibrated probabilities.
"""),
    md("## 5. Individual CPU model smoke tests"),
    code("""from mytravelhelper.models.registry import MODELS, get_registry
registry = get_registry()
samples = {'sentiment': 'Phòng sạch và nhân viên rất thân thiện.', 'zero_shot': 'Tôi cần tìm khách sạn ở Hà Nội.', 'ner': 'Tôi muốn đi Hà Nội vào ngày mai.'}
for key in MODELS:
    start = time.perf_counter()
    model = registry.get(key)
    load_s = time.perf_counter() - start
    start = time.perf_counter()
    if key == 'zero_shot':
        output = model(samples[key], candidate_labels=['tìm khách sạn', 'đặt tour', 'hỏi đường'], hypothesis_template='Yêu cầu này thuộc loại: {}.', multi_label=False)
    else:
        output = model(samples[key])
    warm_s = time.perf_counter() - start
    print(json.dumps({'model': MODELS[key][1], 'load_s': round(load_s, 2), 'inference_s': round(warm_s, 2), 'output': output}, ensure_ascii=False, default=str))
    del model, output
"""),
    md("## 6. Review sentiment and aspect evidence"),
    code("""from mytravelhelper.services.analysis_service import AnalysisService
service = AnalysisService()
review = 'Phòng sạch và nhân viên thân thiện, nhưng giá hơi cao. Bữa sáng ngon.'
review_result = service.analyze_review(review)
print(json.dumps({'overall': review_result['overall_label'], 'aspects': review_result['aspects'], 'warnings': review_result['warnings'], 'elapsed_ms': review_result['elapsed_ms']}, ensure_ascii=False, indent=2))
assert all(review[a['start']:a['end']] == a['evidence_text'] for a in review_result['aspects'])
"""),
    md("## 7. Travel-request intent, entities, and slots"),
    code("""request = 'Tìm giúp tôi khách sạn gần Hồ Gươm cho hai người, hai đêm từ ngày 15 tháng 12.'
request_result = service.analyze_request(request)
print(json.dumps({'intent': request_result['intent'], 'entities': request_result['entities'], 'slots': request_result['slots'], 'clarification': request_result['needs_clarification'], 'elapsed_ms': request_result['elapsed_ms']}, ensure_ascii=False, indent=2))
"""),
    md("## 8. Multi-label travel review topics"),
    code("""topics_result = service.analyze_topics('Đồ ăn ngon, phòng hơi nhỏ, giá hợp lý và xe buýt ở xa.')
print(json.dumps({'topics': topics_result['topics'], 'below_threshold': topics_result['below_threshold'], 'elapsed_ms': topics_result['elapsed_ms']}, ensure_ascii=False, indent=2))
"""),
    md("""## 9. Streamlit application

Run `python -m streamlit run streamlit_app.py`, open the Overview page, then submit one input on each of Review Intelligence, Request Understanding, and Topic Explorer. The Model Lab performs public `HfApi.list_models` search and reports real runtime state. Inference starts only on form submit. Empty, loading, uncertain, partial, unavailable, and error states have distinct messages. First download can take several minutes; warm inference time excludes that download.

![Live Streamlit review analysis](../docs/screenshots/review-real.png)

![Deployed topic analysis](../docs/screenshots/topics-live.png)
"""),
    md("## 10. Functional checks and limitations"),
    code("""import subprocess
check = subprocess.run([sys.executable, '-m', 'pytest', '-q'], cwd=ROOT, text=True, capture_output=True)
print(check.stdout or check.stderr)
assert check.returncode == 0
"""),
    md("""**Limitations.** The sentiment model may misread travel-specific wording and mixed clauses. Zero-shot classifications depend on candidate phrase wording and thresholds. The NER checkpoint may miss or mislabel locations, and its licence needs verification. Temporal parsing supports a documented set of Vietnamese forms and asks for clarification when a date lacks a year or is invalid. Entity spans are candidates, not verified hotels or destinations. CPU execution and cold downloads can be slow, especially on free cloud memory limits. A sequential real-model validation on 3 December 2026 took 72.2 s for review, 32.9 s for request, and 16.2 s for topics. The first two exceed the plan's 15 s and 20 s targets; model swapping under the one-model memory cap contributes to latency. The UI reports elapsed time and does not imply that model scores are calibrated probabilities.
"""),
    md("""## 11. Deployment

Streamlit Community Cloud URL: **https://mytravel-nlp-exercise-h.streamlit.app/**. Verified on **3 December 2026** using Python 3.12.16 and CPU PyTorch 2.6.0. The public review sample returned MIXED with positive food and negative transportation aspects (43.7 s); the request sample returned `find_a_hotel` and the `Hồ Gươm` location candidate; the topic sample returned food, price, accommodation, transportation, and location (12.6 s). The date phrase without a year was flagged for clarification. These are observed model outputs, not guaranteed results for other inputs.
"""),
    md("""## 12. Conclusion and sources

The app demonstrates three free local NLP tasks with structured results and explicit uncertainty. See `docs/Exercise.md` for the assignment and `Exercise_A_Report.pdf` for the detailed Hugging Face research and citations.

- [Hugging Face Tasks](https://huggingface.co/tasks)
- [Hub model search](https://huggingface.co/docs/huggingface_hub/guides/search)
- [Transformers pipelines](https://huggingface.co/docs/transformers/pipeline_tutorial)
- [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud)
"""),
]

notebook = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}})
OUT.parent.mkdir(parents=True, exist_ok=True)
nbf.write(notebook, OUT)
print(OUT)
