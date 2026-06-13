
# 📊 QueryDash | Enterprise Intelligence Platform

QueryDash is a production-grade, low-latency **Conversational Business Intelligence (BI) Engine** designed to bridge the gap between unstructured business logic and relational database structures. By abstracting transactional SQL complexities, the platform enables executive stakeholders, product managers, and data analysts to extract structured metrics directly from active data clusters using natural language processing patterns.

The application architecture utilizes an optimized two-column enterprise workspace layout that integrates the modern **Google GenAI Client Stack** for contextual query compilation and highly responsive client-side data analytics.



## ⚡ Key Core Architecture Features

* **Conversational Relational Compilation:** Seamless semantic translation of unstructured business queries into strict, standard SQLite queries powered by the `gemini-2.5-flash` engine.
* **Defensive Schema Guardrails:** Contextually injected structural constraints that hardcode database boundary criteria into the AI engine, completely eliminating keyword hallucinations and table-column mismatches.
* **Dual-Column Executive Dashboard:** Balanced, high-density asymmetric workspace configuration that renders interactive data arrays side-by-side with automated analytical visualizations.
* **Production-Ready Asset Security:** Cryptographic separation of deployment variables using `python-dotenv` layered with robust `.gitignore` parameters to protect private keys and database files.
* **Corporate Data Portability:** Built-in byte-stream export capabilities allowing administrative users to compress and download real-time filtered analytical outputs as local `.csv` files.
* **High-End Corporate Design System:** Clean, premium interface mapping structured around an executive Deep Slate Gray backdrop (`#0f172a`) balanced with Corporate Blue accents (`#2563eb`) and `Inter` high-readability typography.



## 🏗️ System Architecture & Telemetry Data Flow

```text
  [ User Query ] ──► [ Unstructured Text Input ] ──► [ app.py (Context Guardrails) ]
                                                                 │
                                                    (Google GenAI Client Stack)
                                                                 ▼
  [ Visual Analytics Layer ] ◄── [ dashboard.py ] ◄── [ Pure Executable SQL String ]
  [   & CSV Export Tool    ]   (Local SQLite Node)

## 📊 Relational Database Schema Mapping

The local transaction environment (`enterprise.db`) cleanly structures and process incoming analytical rows based on the following case-sensitive master matrix parameters:

| Column Header | Data Type | Constraint Parameter | Operational System Context |
| --- | --- | --- | --- |
| **`index`** | INTEGER | PRIMARY KEY | Unique Transaction Record Identifier Tag |
| **`SKU Code`** | TEXT | CASE-SENSITIVE | Strict Profile Part-Number Node Identifier |
| **`Design No.`** | TEXT | CASE-SENSITIVE | Grouping Variable for Visual Product Frameworks |
| **`Stock`** | INTEGER | NOT NULL | Volumetric Inventory Levels & Quantities Sold |
| **`Category`** | TEXT | CASE-SENSITIVE | High-Level Corporate Functional Core Segments |
| **`Size`** | TEXT | NOT NULL | Dimensional Stock Attribute Metrics (e.g., S, M, L, XL) |
| **`Color`** | TEXT | NOT NULL | Aesthetic Physical Material Tracking Labels |



## 🛠️ Installation & Environment Deployment Guide

Execute these operations sequentially in your terminal to initialize and mount a local instance of the QueryDash analytics node:

### 1. Clone the Production Repository

```bash
git clone [https://github.com/YOUR_GITHUB_USERNAME/QueryDash-Enterprise-BI.git](https://github.com/YOUR_GITHUB_USERNAME/QueryDash-Enterprise-BI.git)
cd QueryDash-Enterprise-BI



### 2. Isolate Dependencies via Virtual Environment

```bash
# Initialize isolated python virtual directory environment
python -m venv env

# Activate environment node (Windows Environment)
env\Scripts\activate

# Activate environment node (Mac / Linux Environment)
source env/bin/activate



### 3. Install Required Framework Packages

```bash
pip install streamlit pandas numpy google-genai python-dotenv

```

### 4. Configure Local Environment Architecture

Duplicate the secure environment template blueprint to register local variables:

```bash
cp .env.example .env



Open your newly initialized `.env` file and insert your cryptographic developer token:

```text
GEMINI_API_KEY=AIzaSyYourPrivateGoogleDeveloperKeyGoesHere


### 5. Instantiate Local Database Layer

Ensure your source performance tracking ledger is located in the root folder and named exactly `sales_data.csv`, then execute the setup module:

```bash
python db_setup.py



### 6. Boot the Analytics Interface Control Panel

Launch the server node layer directly to mount the interactive frontend web workspace:

```bash
streamlit run dashboard.py





## 🔍 Analytical Query Patterns for Demonstration

The integrated compiler rules have been optimized to handle complex business telemetry tracking patterns out of the box:

* **Macro Volumetric Trends:** `Show total stock per category`
* **Inventory Maximization:** `What are the top 5 SKU Code with the highest stock levels?`
* **Multi-Dimensional Intersection:** `List all analytical records where color is Red and size is M`
* **Attribute Level Clustering:** `Show total stock metrics grouped by Design No.`


## 🛡️ Enterprise Security & Network Compliance Boundaries

* **Credential Sanitization:** Real-time application configurations (`.env`) are intentionally locked out of the tracking array inside `.gitignore` rules to guarantee zero exposure in public repository scopes.
* **Isolated Relational Runtime:** Database query execution runs purely on local memory tracks—ensuring data privacy by removing the need to upload tabular operational profiles to external networks.


QueryDash Data Platform Cluster Framework • Internal Systems Enterprise Network Licensing Authorized

