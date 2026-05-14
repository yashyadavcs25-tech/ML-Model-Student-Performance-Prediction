# 🏗️ SYSTEM ARCHITECTURE
## Student Performance Prediction System

**Architecture Pattern:** MVC-Inspired Modular Design  
**Deployment:** Flask Web Application

---

## 📚 Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [System Components](#2-system-components)
3. [Data Flow](#3-data-flow)
4. [Technology Stack](#4-technology-stack)
5. [Design Patterns](#5-design-patterns)
6. [Deployment Architecture](#6-deployment-architecture)
7. [Security Architecture](#7-security-architecture)

---

## 1. Architecture Overview

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│                    (Web Browser / Client)                    │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/HTTPS
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     PRESENTATION LAYER                       │
│                   (Flask Routes & Templates)                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Upload  │  │ Training │  │ Predict  │  │ Feedback │   │
│  │  Routes  │  │  Routes  │  │  Routes  │  │  Routes  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                    │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────┐ │
│  │ Data Processing │  │ Model Training  │  │ Prediction  │ │
│  │                 │  │                 │  │   Engine    │ │
│  │ • Cleaning      │  │ • Linear Reg.   │  │             │ │
│  │ • Validation    │  │ • Decision Tree │  │ • Load Model│ │
│  │ • Feature Eng.  │  │ • Random Forest │  │ • Predict   │ │
│  │ • EDA           │  │ • XGBoost       │  │ • Evaluate  │ │
│  └─────────────────┘  └─────────────────┘  └─────────────┘ │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                       DATA LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   File I/O   │  │   Database   │  │ Model Storage│      │
│  │              │  │              │  │              │      │
│  │ • CSV/Excel  │  │ • MySQL      │  │ • Pickle     │      │
│  │ • JSON       │  │ • SQLite     │  │ • Joblib     │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```


