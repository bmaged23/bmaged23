<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Bola Maged, Generative AI and Machine Learning Engineer: building LLM agents and RAG systems, fine-tuning LLM, speech and vision models, and shipping ML systems with MLOps and CI/CD">
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/bola-maged-012a3b425/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iI2ZmZiIgZD0iTTQuOTggMy41YTIuNSAyLjUgMCAxIDEgMCA1IDIuNSAyLjUgMCAwIDEgMC01ek0zIDkuNWg0VjIxSDN6TTkuNSA5LjVoMy44djEuNmguMDZjLjUzLTEgMS44My0yLjA2IDMuNzctMi4wNiA0LjAzIDAgNC43NyAyLjY1IDQuNzcgNi4xVjIxaC00di01LjE1YzAtMS4yMy0uMDItMi44MS0xLjcxLTIuODEtMS43MiAwLTEuOTggMS4zNC0xLjk4IDIuNzJWMjFoLTR6Ii8+PC9zdmc+"></a>
  <a href="https://huggingface.co/bola23"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"></a>
  <a href="https://hub.docker.com/u/bmaged23"><img alt="Docker Hub" src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&logo=docker&logoColor=white"></a>
  <a href="https://github.com/bmaged23?tab=repositories"><img alt="All projects" src="https://img.shields.io/badge/All%20projects-24292F?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

## 👋 Hi, I'm Bola

I'm a **Generative AI & Machine Learning Engineer** in **Graz, Austria**. I take AI from idea to production: **LLM agents and RAG**, **speech AI**, **document and vision models**, trained, measured and shipped with Docker, CI/CD and monitoring.

- 💼 **1+ year of production GenAI** as a Generative AI Engineer at **Media Sci**: multimodal RAG with vision-language models, LangGraph agents with guardrails and human review, and Emirati Arabic speech recognition fine-tuned to **11.3% WER**.
- 🎓 **Master's student in Data Science & AI** at FH JOANNEUM, Graz (Machine Learning & Generative AI track) · **Bachelor's in Artificial Intelligence**, Cairo University.
- 📏 **I measure what I build.** My projects publish their evaluations with the raw results behind them, and say what did not work.
- 🌍 English (fluent) · Arabic (native) · German (A1, currently learning)
- 🤝 **Open to AI / ML engineering roles.** Let's talk on [LinkedIn](https://www.linkedin.com/in/bola-maged-012a3b425/).

## 🚀 Featured projects

Each one has tests, CI and a written evaluation with its raw results.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/bmaged23/industrial-pulse"><img src="assets/projects/industrial-pulse.jpg" width="100%" alt="IndustrialPulse console: flights left for each engine, most urgent first"></a>
<h3><a href="https://github.com/bmaged23/industrial-pulse">IndustrialPulse</a></h3>
<p>Predictive maintenance for turbofan engines: forecasts remaining useful life with an explanation, streams sensor data through Kafka and retrains only after an engineer approves.</p>
<p>📉 <b>14.9–25.1</b> cycles error (RMSE, NASA C-MAPSS)<br>⚡ <b>55 ms</b> from sensor to stored result<br>🛡️ <b>0</b> events lost in 5 failure tests<br>🔁 retraining on new engines: error <b>51 → 29</b></p>
<p><code>PyTorch</code> <code>Kafka</code> <code>Airflow</code> <code>Prometheus</code> <code>Grafana</code> <code>Docker</code></p>
<p>🔗 <a href="https://bmaged23.github.io/industrial-pulse/">Case study</a> · <a href="https://bmaged23.github.io/industrial-pulse/demo/">Demo</a> · <a href="https://hub.docker.com/r/bmaged23/industrial-pulse">Docker Hub</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/bmaged23/SecureAgent-RAG"><img src="assets/projects/secureagent-rag.jpg" width="100%" alt="SecureAgent-RAG: one request passing through nine security controls"></a>
<h3><a href="https://github.com/bmaged23/SecureAgent-RAG">SecureAgent-RAG</a></h3>
<p>A multi-agent customer-support RAG built to measure what nine security controls buy, and what they cost, in attacks stopped, false refusals, tokens and latency.</p>
<p>🛡️ all nine controls stopped <b>60/60</b> fresh attacks (baseline 52/60)<br>🧪 the verifier caught <b>17/18</b> poisoned documents<br>⚖️ the price: <b>9</b> more benign requests refused out of 60<br>🔬 research prototype, small samples</p>
<p><code>LangGraph</code> <code>FastAPI</code> <code>Groq</code> <code>Prompt Guard</code> <code>PostgreSQL</code> <code>Docker</code></p>
<p>🔗 <a href="https://github.com/bmaged23/SecureAgent-RAG/blob/main/docs/ANALYSIS.md">Analysis</a> · <a href="https://hub.docker.com/r/bmaged23/secureagent-rag">Docker Hub</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/bmaged23/MemTrellis"><img src="assets/projects/memtrellis.jpg" width="100%" alt="MemTrellis: how messages are written to memory and read back for an agent"></a>
<h3><a href="https://github.com/bmaged23/MemTrellis">MemTrellis</a></h3>
<p>A long- and short-term memory layer for AI agents: messages, facts, summaries and exact recall on an append-only, hash-chained ledger. Python library and Docker service (alpha).</p>
<p>🔎 <b>92.1%</b> of LongMemEval-S questions find all their sessions in the top 5<br>📈 evidence selection <b>65.1% → 84.9%</b><br>✅ <b>39/44</b> answers correct from original messages<br>📏 own scorer, not an official benchmark score</p>
<p><code>Python</code> <code>SQLite</code> <code>PostgreSQL</code> <code>BM25 + embeddings</code> <code>Docker</code></p>
<p>🔗 <a href="https://github.com/bmaged23/MemTrellis#-evaluation">Evaluation</a> · <a href="https://hub.docker.com/r/bmaged23/memtrellis">Docker Hub</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/bmaged23/distill-vs-finetune"><img src="assets/projects/distill-vs-finetune.jpg" width="100%" alt="Distill vs Fine-tune: fine-tuning beats distillation on the voice-command test set"></a>
<h3><a href="https://github.com/bmaged23/distill-vs-finetune">Distill vs Fine-tune</a></h3>
<p>Does a small model learn more from human labels, from a big teacher model (distillation), or from both? Three experiments on text, images and speech.</p>
<p>🗣️ EN/AR voice commands, Qwen3.5-9B → 0.8B: fine-tuning wins, <b>77.4%</b> vs 69.6% intent<br>🖼️ CIFAR-10: 70/30 hybrid <b>93.51%</b>, tied with distillation<br>🎙️ AMI meetings, Whisper medium → tiny: fine-tuning best, <b>15.32%</b> WER</p>
<p><code>Transformers</code> <code>LoRA</code> <code>vLLM</code> <code>Whisper</code> <code>Qwen3.5</code></p>
<p>🔗 <a href="https://github.com/bmaged23/distill-vs-finetune#readme">Results</a> · <a href="https://huggingface.co/bola23/Qwen3.5-0.8B-LoRA-Voice-Commands-EN-AR">Model on Hugging Face</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/bmaged23/linguabridge-en-de-sts"><img src="assets/projects/linguabridge.jpg" width="100%" alt="LinguaBridge: a bilingual voice conversation in the app"></a>
<h3><a href="https://github.com/bmaged23/linguabridge-en-de-sts">LinguaBridge</a></h3>
<p>Real-time English ⇄ German speech-to-speech: translate, talk or learn together, with interruptions and persistent memory. Speech runs on a local GPU; the LLM streams from Ollama Cloud.</p>
<p>⚡ <b>2.53 s</b> median to first audio<br>🚀 GPU speech synthesis <b>5.6×</b> faster than CPU<br>🎧 noisy mixed speech: WER <b>14.32% → 9.40%</b> after a targeted fix</p>
<p><code>Qwen3-ASR</code> <code>Kokoro</code> <code>Piper</code> <code>Ollama</code> <code>FastAPI</code> <code>Docker</code></p>
<p>🔗 <a href="https://bmaged23.github.io/linguabridge-en-de-sts/demo.html">Watch the demo</a> · <a href="https://hub.docker.com/r/bmaged23/linguabridge-en-de-sts">Docker Hub</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/bmaged23/multimodal-document-parser"><img src="assets/projects/document-parser.jpg" width="100%" alt="Multimodal Document Parser: a source PDF page beside its parsed table"></a>
<h3><a href="https://github.com/bmaged23/multimodal-document-parser">Multimodal Document Parser</a></h3>
<p>Compares PaddleOCR, quantized dots.mocr and Unlimited-OCR 2 on a 6 GB GPU, with source-linked evaluation and an interactive viewer for text, handwriting, tables, charts and images.</p>
<p>🎯 dots.mocr: <b>91.67%</b> visual-region recall<br>📊 <b>80.96%</b> table row/value matching<br>💻 quantized default runs on a 6 GB GTX 1660 Ti</p>
<p><code>PaddleOCR</code> <code>dots.mocr</code> <code>Unlimited-OCR 2</code> <code>Gemma</code> <code>Docker</code></p>
<p>🔗 <a href="https://bmaged23.github.io/multimodal-document-parser/">Interactive demo</a> · <a href="https://bmaged23.github.io/multimodal-document-parser/evaluation/">Evaluation</a> · <a href="https://hub.docker.com/r/bmaged23/multimodal-document-parser">Docker Hub</a></p>
</td>
</tr>
</table>

## 🧩 More projects

| Project | What it does | Result |
| --- | --- | --- |
| 🤖 [Fitness Multi-Agent RAG](https://github.com/bmaged23/Fitness_multiagent_RAG) · [demo](https://bmaged23.github.io/Fitness_multiagent_RAG/demo.html) | Three cooperating agents plan grounded workouts and nutrition, with voice in and out | **99%** faithfulness, **82%** recall@5 on a 100-question set |
| 🤖 [MarketDeepAgent](https://github.com/bmaged23/MarketDeepAgent) | Grocery marketplace with a DeepAgents shopping assistant, hybrid search and confirmed orders | **100/100** agent and journey checks in the released image |
| 🎙️ [Voca](https://github.com/bmaged23/voice-conversation) · [demo](https://bmaged23.github.io/voice-conversation/demo.html) | English voice assistant with streaming replies and interruptions | **6.60%** WER on 40 human recordings |
| 👁️ [Face Recognition & Attendance](https://github.com/bmaged23/face-recognition-attendance) | GPU face recognition with AdaFace, a persistent gallery and a REST API | **113.5 ms** median probe latency in the released image |
| 👁️ [Multi-Person Attention Tracking](https://github.com/bmaged23/multi-person-attention-tracking) | Tracks where several people are looking, with YOLO and MediaPipe | **69.6 ms** median detection on GPU |
| 👁️ [Active-Speaker Detection](https://github.com/bmaged23/train-rnn-asd) | Finds who is speaking from face video: BiLSTM, CNN+LSTM and a VLM | **92.90%** accuracy, **93.22%** F1 |
| 📈 [RetailMind](https://github.com/bmaged23/retailmind-ai-forecasting) | Demand forecasts and reorder suggestions with fine-tuned Timestral 209M | best of **15** model variants on **4,366** products |
| 📊 [RainScope ML](https://github.com/bmaged23/rainscope-ml) | Rain prediction: TabM and TabICLv2 against classical baselines | ROC-AUC **0.893** (TabM) |

## 🧭 Experience & education

| When | Role | Where |
| --- | --- | --- |
| Expected 2027 | 🎓 **Master's in Data Science & AI**, Machine Learning & Generative AI track | FH JOANNEUM, Graz |
| Aug 2025 – Oct 2026 | 💼 **Generative AI Engineer**: multimodal RAG, LangGraph agents, Arabic speech recognition, Docker, Kubernetes, CI/CD | Media Sci |
| Sep 2024 – May 2025 | 🧪 **Generative AI Intern** (professional training), AI & Data Science track | DEPI, Egypt |
| Jul – Sep 2024 | 📈 **ML Data Analyst Intern**: fraud detection with TensorFlow, Power BI reporting | NTI, Egypt |
| 2021 – 2025 | 🎓 **Bachelor's in Artificial Intelligence** | Cairo University |

📜 **Certifications.** Coursera: Machine Learning, Deep Learning and NLP Specializations · Generative AI with Large Language Models · Reinforcement Learning from Human Feedback. Udemy: PyTorch for Deep Learning Bootcamp.

## 🛠️ Tech stack

| Focus | Tools |
| --- | --- |
| **LLMs & agents** | ![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black) ![vLLM](https://img.shields.io/badge/vLLM-30A2FF?style=flat-square&logo=vllm&logoColor=white) ![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white) ![Qdrant](https://img.shields.io/badge/Qdrant-DC244C?style=flat-square&logo=qdrant&logoColor=white) |
| **Machine learning** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) |
| **Speech & vision** | ![NVIDIA NeMo](https://img.shields.io/badge/NVIDIA%20NeMo-76B900?style=flat-square&logo=nvidia&logoColor=white) ![Whisper](https://img.shields.io/badge/Whisper-412991?style=flat-square) ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white) ![YOLO](https://img.shields.io/badge/YOLO-111F68?style=flat-square&logo=ultralytics&logoColor=white) ![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=flat-square&logo=mediapipe&logoColor=white) ![PaddleOCR](https://img.shields.io/badge/PaddleOCR-2932E1?style=flat-square) |
| **MLOps & serving** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![Apache Kafka](https://img.shields.io/badge/Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white) ![Apache Airflow](https://img.shields.io/badge/Airflow-017CEE?style=flat-square&logo=apacheairflow&logoColor=white) |
| **Data & apps** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) ![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) |

---

<p align="center">
  Thanks for stopping by! The fastest way to reach me is <a href="https://www.linkedin.com/in/bola-maged-012a3b425/">LinkedIn</a>.
</p>
