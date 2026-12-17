# Hi, I'm Rithvik Rahul Prabhakaran

M.S. Computer Science student at UC Davis (expected June 2028). I build LLM applications and ML models: retrieval systems, agent tooling, and tabular and satellite-data classifiers.

**Looking for:** Summer 2027 ML / AI engineering internships and full-time roles from June 2028.

[LinkedIn](https://linkedin.com/in/rithvikrahul) · [Portfolio](https://rithvik-portfolio-ejfm.vercel.app/) · [Wildfire dashboard (Tableau)](https://public.tableau.com/app/profile/rithvik.rahul/viz/CaliforniaWildfireEscalationDashboard/WillItGrowCaliforniawildfireescalation1992-2024) · rrprabh@ucdavis.edu

## Selected projects

| Project | What it is | Stack |
|---|---|---|
| [Will It Grow? California wildfire escalation](https://github.com/pavan-nuthi/sta221-wildfire) | Team of 4, STA 221. Predicts which California fires reach 300 acres. I built the random forests (ROC-AUC 0.83 on 2021–2024 fires) and the SHAP, risk-map and calibration figures, plus a [Tableau dashboard](https://public.tableau.com/app/profile/rithvik.rahul/viz/CaliforniaWildfireEscalationDashboard/WillItGrowCaliforniawildfireescalation1992-2024) of 283K fires. | Python, scikit-learn, SHAP, Tableau |
| Secure RAG Note Agent | Co-built. RAG with Bell–LaPadula and role-based access enforced at login (JWT), retrieval (PostgreSQL Row-Level Security on pgvector) and a response auditor that flags inference leaks. 8-case pytest attack suite. | FastAPI, PostgreSQL, pgvector, pytest |
| Cornstellation | Hack the Harvest, Best Use of Nemotron, team of 4. Grain vs. silage maize classification from Sentinel-1/2 time series. I built the Random Forest + NVIDIA Nemotron backend, where an agent gathers weather, elevation and public-record evidence around each prediction. | Python, Random Forest, NVIDIA Nemotron |
| MCP server for ResilientDB | Co-built. A Python MCP server that lets AI agents (Claude Desktop) deploy and run smart contracts and read and write transactions via GraphQL. | Python, MCP, GraphQL |
| [BankingQLoRA](https://github.com/Rithz7/BankingQLoRA) | QLoRA fine-tuning of Qwen models with a RAG knowledge layer and a Streamlit app for banking service workflows. | Python, QLoRA, LangChain, Streamlit |
| [Amtrak delay analysis](https://github.com/Rithz7/Amtrak-delay-analyzer) | Team of 4, STA 220. I built the cron-run API scraper (2.3M+ records into SQLite), the SQL queries and a Random Forest delay model (R² 0.78, MAE 8 min). | Python, SQLite, scikit-learn |
| [OptiML Suite](https://github.com/Rithz7/OptiML-master) | Co-built AutoML web app over 15+ PyCaret algorithms. Published in Proc. ICRDCT 2025. | Python, PyCaret |

## Skills

- **Languages:** Python, SQL, Java
- **LLMs & GenAI:** RAG, MCP, NVIDIA Nemotron, GPT-4o, Llama 3, Ollama, embeddings
- **ML:** scikit-learn, TensorFlow/Keras, PyCaret, CNNs, transfer learning
- **Backend & data:** FastAPI, Spring Boot, GraphQL, PostgreSQL, pgvector, DynamoDB, SQLite
- **Cloud & tools:** AWS (Lambda, API Gateway), Docker, pytest, Streamlit, Tableau, Git

## Publications

- "OptiML Suite: Streamlined Solutions for Data-Driven Model Development," Proc. ICRDCT 2025, SciTePress
- "Addressing the Limitation of VGG19 in Pneumonia Detection using DenseNet Model-201," NCRRAC 2024
