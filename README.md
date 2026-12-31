# Nivash Sharma

Software engineering intern at Eureka Innovations, Sri Lanka. I'm also studying Physical Science with ICT at the University of Sri Jayewardenepura.

I mostly write Python. These days I'm working on LLM stuff, and that's where I want to go next: LLM engineering first, then research.

[LinkedIn](https://www.linkedin.com/in/nivash-sharma) · [Portfolio](https://furiousnivas7.github.io/portfolio/) · open to remote work

### What I'm working on

**[veritas-ai](https://github.com/furiousnivas7/veritas-ai)** pulls claims out of PDFs, Word files and spreadsheets using a small model (qwen3:4b) running on my laptop. Small models make things up, so nothing gets saved unless the quote and the number are actually in the document. In one test the model returned `currency: null` for every claim, even when its own quote said "LKR 7 million", so plain code handles that part now. Search across documents is half done. Finding contradictions between them comes after that.

**[payirbot-ai](https://github.com/furiousnivas7/payirbot-ai)** is a Raspberry Pi robot that follows a line, stops at each plant, takes a photo and checks the leaf for disease with a TFLite model. It has to ignore walls and hands, so there's a simple leaf colour check before the model runs.

**[proofpay](https://github.com/furiousnivas7/proofpay)** is my PayPal AI Hackathon 2026 project: milestone payments for freelancers. The backend works against PayPal Sandbox. The AI part and the UI aren't built yet.

### Other projects

- [py-distributed-compute](https://github.com/furiousnivas7/py-distributed-compute): MapReduce in Python with my own TCP protocol. 89 tasks/sec with one worker, 691 with eight, all on one M2 ([numbers](https://github.com/furiousnivas7/py-distributed-compute/blob/main/docs/performance_baseline.md)). No auth or TLS, so don't put it on the internet.
- [price-pulse](https://github.com/furiousnivas7/price-pulse): tracks product prices and sends an alert when they drop.
- [Multilingual-Feedback-Analyzer-API](https://github.com/furiousnivas7/Multilingual-Feedback-Analyzer-API): customer feedback in Tamil, Sinhala, English, and the Singlish/Tanglish people really type.
- [smartphone-addiction-predictor](https://github.com/furiousnivas7/smartphone-addiction-predictor): university ML project, React + Flask + XGBoost.
- [Ordinal logistic regression](https://logistic-regression-seven.vercel.app): written from scratch, on data from 1,166 students. Previous SGPA mattered far more than anything else.

### Research

I have a proposal on rotation-induced selection bias in LLM-driven metaheuristic design. Still at proposal stage.

### Tools

Python, TypeScript, SQL, some Java and C++. FastAPI, Flask, Express, SQLAlchemy, Postgres, SQLite, Docker. TensorFlow, scikit-learn, XGBoost, OpenCV, Ollama, Gemini API. Trying out LangGraph and MCP.
