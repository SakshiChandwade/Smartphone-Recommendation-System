# 📱 Next-Gen Smartphone Recommendation Engine & AI Assistant

A premium, full-stack predictive web application built using **Flask (Python)** and **MongoDB** that matches and suggests smartphones dynamically from a bulk dataset. It features an advanced 3D-inspired glassmorphism filter dashboard alongside an integrated interactive AI Assistant.

---

## 🚀 Key System Features

- **✨ Real-Time Phone Matcher:** Advanced frontend search engine filtering via Brand, Model Designation, Budget Ranges, Max Price limits, RAM configurations, Battery capacity, and Camera sensor nodes.
- **🛠️ Intelligent Price Fallback Matrix:** Automated backend data cleaning pipeline that dynamically calculates and resolves missing or zero price records based on model-tier keyword classification (e.g., Ultra, Fold, Pro, Note series defaults).
- **💬 Conversational AI Assistant:** Integrated, real-time chatbot interface providing instant contextual guidance regarding device properties and performance capabilities.
- **🎨 Client-Attractive Interface:** Clean, high-fidelity responsive layout leveraging Tailwind CSS micro-interactions, dark cyber-themed glass effects, and clean typography.

---

## 📁 Project Architecture

Based on the official directory tree structure:

```text
SMARTPHONE_RECOMMENDATION_SYSTEM/
│
├── .venv/                     # Python Virtual Environment
├── backend/
│   ├── routes/                # Route configuration layers
│   ├── app.py                 # Main Flask Application Server
│   ├── chatbot.py             # Conversational AI logic and text matrices
│   ├── database.py            # MongoDB pipeline engine & CSV parser
│   ├── recommendation.py      # Core algorithmic lookup filters
│   └── requirements.txt       # Python package dependencies
│
├── dataset/                   # Bulk raw smartphone CSV records
│
└── frontend/
    ├── Static/
    │   ├── css/               # Custom UI styles
    │   └── js/
    │       └── app.js         # AJAX API connector script
    └── index.html             # High-fidelity dashboard view template