<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <img width="100%" alt="Nivash Sharma. AI Engineering, LLM Systems, Backend. I build LLM systems you can verify, and the backends that run them." src="./assets/hero-light.svg" />
</picture>

**Sri Lanka** · Open to remote opportunities · [LinkedIn](https://www.linkedin.com/in/nivash-sharma) · [Portfolio](https://furiousnivas7.github.io/portfolio/)

## About

I'm a Software Engineering Intern at **Eureka Innovations** and a Physical Science with ICT undergraduate at the **University of Sri Jayewardenepura**.

The problem that interests me most is getting useful work out of language models without having to trust them blindly. I'm building toward a career in LLM engineering and AI research.

## Featured projects

### [VERITAS AI](https://github.com/furiousnivas7/veritas-ai): document claims you can trace

**Problem:** language models invent numbers and sources. That makes them risky for reading reports and contracts.

**What I built:** a pipeline that reads PDF, Word and Excel files and extracts claims with a local 4B model. Code then checks every claim against the original text.

```mermaid
flowchart LR
    A["PDF, DOCX, XLSX"] --> B["Docling parser"]
    B --> C["Text with page and cell locations"]
    C --> D["Local LLM proposes claims"]
    D --> E{"Found in the source?"}
    E -- "yes" --> F["Claim + evidence in SQLite"]
    E -- "no" --> G["Rejected"]
```

- **Key decision:** *the model proposes, deterministic code decides.* Evidence is always copied from the document, never from the model's output. ([design record](https://github.com/furiousnivas7/veritas-ai/blob/main/docs/decisions/ADR-002-claim-extraction.md))
- **Reproducible:** every run stores its prompt version, a hash of the prompt and schema, the model and the seed.
- **Status:** ingestion, extraction and entity resolution work, with 581 tests. Hybrid retrieval is in progress, and contradiction detection comes after it.

`Python` `Ollama` `Qwen3` `Docling` `Pydantic` `SQLAlchemy` `SQLite`

### [py-distributed-compute](https://github.com/furiousnivas7/py-distributed-compute): MapReduce from scratch

**Problem:** I wanted to understand how distributed systems survive failure, not only use one.

**What I built:** a master-worker engine with its own TCP protocol, heartbeats, scheduling and automatic retries.

- **Result:** throughput grew 7.8×, from 89 to 691 tasks per second, going from 1 to 8 workers on one machine. ([benchmark and method](https://github.com/furiousnivas7/py-distributed-compute/blob/main/docs/performance_baseline.md))
- **Key decision:** lost workers trigger a retry, but errors in the task itself don't, because running a broken function again won't fix it. ([architecture](https://github.com/furiousnivas7/py-distributed-compute/blob/main/docs/architecture.md))
- **Tested:** more than 600 tests, including crash and reconnection cases.

`Python` `asyncio` `multiprocessing` `TCP`

### [PayirBot AI](https://github.com/furiousnivas7/payirbot-ai): a rover that inspects plants

**Problem:** checking crops for disease by hand is slow.

**What I built:** a line-following Raspberry Pi robot. It stops at each plant, takes a photo and classifies leaf disease on the device.

- **Key decision:** a quick leaf-colour check rejects walls, hands and dark photos before the model runs.
- **Safety:** a watchdog stops the motors if the control loop stalls or the dashboard goes quiet.
- **Model:** MobileNetV2 transfer learning, exported to TensorFlow Lite.

`Python` `C++17` `TensorFlow Lite` `Raspberry Pi` `Streamlit`

### More projects

| Project | What it does | Evidence |
|:--|:--|:--|
| [ProofPay](https://github.com/furiousnivas7/proofpay) | Milestone payments for freelancers, for the PayPal AI Hackathon 2026. FastAPI backend with retry-safe payments and verified webhooks | 127 passing tests |
| [price-pulse](https://github.com/furiousnivas7/price-pulse) | Multi-store price tracker with scheduled checks and price-drop alerts | 529 passing tests, 95% coverage |
| [Smartphone Addiction Predictor](https://github.com/furiousnivas7/smartphone-addiction-predictor) | Full-stack ML app comparing XGBoost, CatBoost and Random Forest | 0.948 ROC AUC on 138k samples |
| [Multilingual Feedback Analyzer](https://github.com/furiousnivas7/Multilingual-Feedback-Analyzer-API) | LLM-based feedback analysis for Tamil, Sinhala, English and mixed text | TypeScript API with Gemini |

## Research

- **LLM-driven metaheuristic design** (proposal stage): investigating rotation-induced selection bias when language models design optimisation algorithms.
- **Ordinal logistic regression from scratch:** a study of what predicts CGPA class for 1,166 students, with the likelihood, gradient and model selection written by hand. ([notebook](https://logistic-regression-seven.vercel.app))

## How I work

- **Write decisions down.** Design records explain what I chose and why.
- **Test failure, not only success.** Crashes, retries and bad input get their own tests.
- **Make results repeatable.** Prompts, seeds and benchmark steps are recorded.
- **Say what doesn't work yet.** My project docs separate what is built from what is planned.

## Technical skills

| Area | Tools |
|:--|:--|
| **Languages** | Python, TypeScript, JavaScript, SQL, Java |
| **LLM engineering** | Ollama, Gemini API, OpenAI API, structured extraction, grounding and validation, prompt versioning |
| **Machine learning** | scikit-learn, XGBoost, CatBoost, TensorFlow, TensorFlow Lite, OpenCV, pandas |
| **Backend and data** | FastAPI, Flask, Express, Pydantic, SQLAlchemy, Prisma, PostgreSQL, SQLite |
| **Tools** | Docker, Git, pytest, Streamlit, Raspberry Pi, Linux |

**Currently exploring:** hybrid retrieval and RAG evaluation, agent workflows with LangGraph, and the Model Context Protocol (MCP).

## Team projects

I have 21 merged pull requests across 5 public team repositories. They include customer and dashboard endpoints for a [repair-shop management API](https://github.com/AllFix2026/Service-Repair-Management-System-Api/pulls?q=is%3Apr+is%3Amerged+author%3Afuriousnivas7).

## Contact

I'm interested in AI engineering, LLM engineering and research roles. The best way to reach me is [LinkedIn](https://www.linkedin.com/in/nivash-sharma).
