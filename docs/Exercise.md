## 1 Objectives

* Research the Hugging Face platform and apply free natural language processing models (running directly on your machine with the transformers library) to build intelligent analysis features for a virtual travel assistant application, with a user interface built with Streamlit.
* Research Hugging Face’s paid services (Inference Providers, Spaces running on compute) at the level of how they are billed and what benefits they offer over the free option; hands-on use is not required.

## 2 Requirements

* **Exercise A:** research and write a report on the following topics (submit a PDF file):
  * What is Hugging Face? What services does Hugging Face provide? Which services are free to use and which are paid? (at an overview level)
  * An overview of Hugging Face Tasks and details of the following Tasks (What is the Task used for? What are its input/output? Examples of suitable models; common limitations):
    * Text Classification
    * Zero-Shot Classification
    * Token Classification
  * Details of how to use the `huggingface_hub` library (Hub Python Library) to search for suitable models: the `HfApi.list_models` function and its main filter parameters (`search`, `pipeline_tag`, `sort`, `limit`).
  * Details of how to run models directly on your machine with the `pipeline` function of the `transformers` library for the Tasks above: installing the library, downloading and caching models, the required machine resources (CPU, RAM), and the limitations (speed, model size, supported languages).
  * Paid services (research only; hands-on work is not required):
    * How Hugging Face pricing works: the account plans (Free, PRO, Team/Enterprise), the monthly credits for Inference Providers, and the charges for usage beyond those credits.
    * Inference Providers: what the service is, how to use it at an overview level (Access Token, `InferenceClient` versus sending HTTP requests directly), and the meaning of common errors (401, 402, 403, 404, 410, 429).
    * Compare Inference Providers with running models locally: the required machine resources, speed, the model sizes that can be used, and the additional advanced features that could be built (e.g., using a large language model to summarize reviews or answer travel questions).
    * Hugging Face Spaces: the SDK types, the hardware, which types of Space can be created for free and which require a paid plan; compare them with Streamlit Community Cloud (free) for deploying a Streamlit application.
  * Propose a basic processing flow for the following features using locally run models (clearly state the Task, the model used, and the input/output of each step):
    * From a user’s review of a trip, analyze the sentiment of the review (positive, negative, neutral).
    * From a request entered by the user, classify the intent (e.g., find a hotel, book a tour, ask for directions) and extract the entities (location, time, ...).
    * From a user’s review of a trip, identify which topics the review talks about (e.g., food, accommodation, price, transportation).
* **Exercise H:** complete the tasks in the Exercises section.

## 3 Exercises

Use a notebook to present the process of building **MyTravelHelper**, a travel assistant application that uses free Hugging Face models running locally (the `transformers` library) to analyze text and Streamlit to build its user interface. The exercise uses only free services; there is no need to buy credits or upgrade your account.

The notebook must include the following:
* Objectives and requirements analysis.
* A description of the overall architecture (pipeline diagram).
* The environment setup process: installing the libraries (`transformers`, the CPU build of `torch`, `streamlit`) and downloading the models to your machine.
* An introduction to the models to be used (model name, Task, supported languages, size, reasons for the choice) and how to find these models with `huggingface_hub`.
* Basic testing of the environment setup by trying out each model on sample data.
* Running the application (a Streamlit interface for entering text and displaying the analysis results), with basic testing of how it works and of the extended features (if any).

**Advanced tasks (2 points each):**
* Analyze the sentiment of travel reviews, including aspect-based analysis, e.g., price, service, rooms, food.
* Classify intents and extract entities from user requests.
* Detect the topics mentioned in travel reviews.
* Deploy the application to Streamlit Community Cloud (free) and record the link to the application in the notebook.

The submission includes: the notebook, the Python source files (`.py`), separate modules (if any), and a `requirements.txt` file listing the libraries to install. Do not submit the downloaded model files (the cache folder); the models will be downloaded again when the application runs.

## 4 Guides

* **Free resources (used in the exercise):**
  * Tasks: https://huggingface.co/tasks
  * List of models: https://huggingface.co/models
  * Searching for models with `huggingface_hub`: https://huggingface.co/docs/huggingface_hub/guides/search
  * Pipelines in the `transformers` library: https://huggingface.co/docs/transformers/pipeline_tutorial
  * Streamlit: https://docs.streamlit.io/
  * Streamlit Community Cloud: https://docs.streamlit.io/deploy/streamlit-community-cloud
* **Paid services (research only):**
  * Pricing: https://huggingface.co/pricing
  * Inference Providers: https://huggingface.co/docs/inference-providers/index
  * Inference Providers pricing: https://huggingface.co/docs/inference-providers/pricing
  * `InferenceClient`: https://huggingface.co/docs/huggingface_hub/guides/inference
  * Access Token: https://huggingface.co/docs/hub/security-tokens
  * Account Billing page: https://huggingface.co/settings/billing
  * Spaces: https://huggingface.co/docs/hub/spaces

---

* **Note:** Free accounts currently have no monthly credits for Inference Providers (you need to buy credits or upgrade to PRO; the PRO plan includes $2 of credits per month). Creating a new Space that runs on compute (Gradio, Docker) also requires a paid plan; Free accounts can only create Static Spaces and at most 2 Gradio Spaces running on ZeroGPU. These policies may change, so check the Pricing page again when doing the exercise.
* **Note:** Searching for models with `huggingface_hub` and downloading public models do not require an Access Token. On the first run, the pipeline downloads the model and stores it in the cache folder (`~/.cache/huggingface` by default); choose small models (DistilBERT, mDeBERTa-base, ...) so that they can run on a CPU, and use `@st.cache_resource` so that Streamlit loads each model only once.
* **Note:** Reviews and requests written in Vietnamese require multilingual models, e.g., `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7` for Zero-Shot Classification; many popular models support English only.
* **Note:** Applications on Streamlit Community Cloud are connected to a GitHub repository and have limited memory (about 2.7 GB of RAM according to Streamlit’s documentation), so choose small models and declare all required libraries in `requirements.txt`.[cite: 1, 2, 3, 4, 5]