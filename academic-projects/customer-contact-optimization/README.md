# Customer Contact Optimization

### Business-Driven Machine Learning and Predictive Analytics

**Developer:** Adam Cole  
**Institution:** Mount Royal University  
**Course:** COMP 3625 — Artificial Intelligence  
**Project Type:** Academic Project with Portfolio Documentation

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy)
![Status](https://img.shields.io/badge/Status-Completed-green)

---

## Project Overview

This project explores how machine learning can support
financially informed business decisions by identifying
profitable customer contact opportunities.

Rather than evaluating predictive models exclusively
through classification accuracy, the project incorporates
the financial consequences of contacting customers into
the decision-making process.

The objective is to answer a practical business question:

> Which customers should a company contact to maximize
> expected profitability while minimizing unnecessary
> marketing expenses?

The application combines model comparison, preprocessing,
cross-validation, hyperparameter optimization, financial
evaluation, model persistence, and prediction on new
customer datasets.

---

## Key Results

| Metric | Result |
|---|---|
| Classification Models Compared | 4 |
| Available Model Selection Metrics | 5 |
| Cross-Validation Folds | 5 |
| Simulated Contact Cost | $10 per customer |
| Assumed Financial Return Rate | 4% |
| Best Recorded Profit-Based Model | Random Forest |
| Recorded Simulated Profit | Approximately $18,259 |

The financial results represent simulated outcomes
under defined business assumptions rather than
actual campaign revenue.

---

## Business Problem

Contacting every potential customer during a marketing
campaign can result in unnecessary expenses.

Conversely, failing to contact customers who are likely
to respond positively can result in missed financial
opportunities.

A successful predictive system must therefore consider:

- Probability of customer response.
- Cost of contacting each customer.
- Potential financial return.
- Consequences of incorrect predictions.
- Overall campaign profitability.

This project demonstrates how machine learning can
be used as a decision-support tool rather than
simply a classification mechanism.

---

## Machine Learning Models

Four classification algorithms were evaluated.

| Model | Purpose |
|---|---|
| K-Nearest Neighbours | Classification based on neighbouring observations |
| Logistic Regression | Probability-based binary classification |
| Decision Tree | Rule-based classification |
| Random Forest | Ensemble-based classification |

The application supports model selection based on
multiple evaluation criteria:

- Accuracy
- Profit
- Recall
- Specificity
- F1 Score

This allows the model selection process to reflect
different analytical and business objectives.

---

## System Architecture

```mermaid
flowchart TD
    A[Historical Customer Data] --> B[Data Preparation]
    B --> C[Training and Test Split]
    C --> D[Classification Pipelines]
    D --> E[Cross-Validation]
    E --> F[Model Selection]
    F --> G[Hyperparameter Optimization]
    G --> H[Trained Model]
    H --> I[Model Persistence]

    J[New Customer Data] --> K[Prediction Pipeline]
    I --> K
    K --> L[Success Probability]
    L --> M[Expected Utility Calculation]
    M --> N[Contact Recommendation]
    N --> O[CSV Results]

    P[Synthetic Dataset Generator] --> J
```

---

## Financial Decision Model

The prediction application calculates the expected
utility of contacting an individual customer.

$$
EU_i = p_i \times r \times B_i - C
$$

Where:

| Variable | Description |
|---|---|
| EU | Expected utility |
| p | Predicted probability of success |
| r | Assumed financial return rate |
| B | Customer balance |
| C | Cost of contacting the customer |

The configured financial assumptions are:

- Contact cost: $10
- Return rate: 4%

A customer is recommended for contact when the
expected utility is greater than zero.

This introduces a financial decision layer between
model predictions and actionable recommendations.

---

## Implemented Features

### Model Training

- Multiple classification algorithms.
- Pipeline-based preprocessing.
- Training and testing dataset separation.
- Five-fold cross-validation.
- User-selectable evaluation metrics.
- Hyperparameter tuning using GridSearchCV.

### Model Persistence

- Serialization of trained models.
- Reusable trained model files.
- Separation of training and prediction workflows.

### Customer Prediction

- Prediction on new customer datasets.
- Probability estimation.
- Expected utility calculation.
- Financially informed contact recommendations.
- CSV output generation.

### Synthetic Data Generation

- Configurable dataset size.
- Custom dataset filenames.
- Compatible feature structure.
- One-hot encoded categorical features.
- Synthetic customer records for testing.

---

## Technical Documentation

| Document | Description |
|---|---|
| [Methodology](METHODOLOGY.md) | Data preparation, model training, evaluation and financial decision logic |
| [Results and Analysis](RESULTS.md) | Model performance, profitability, interpretation and limitations |

---

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Pandas | Dataset manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning implementation |
| GridSearchCV | Hyperparameter optimization |
| Pickle | Model serialization |
| CSV | Dataset storage and prediction output |
| Git | Version control |
| GitHub | Source code and technical documentation |

---

## Software Engineering and Data Science Concepts

- Supervised machine learning.
- Binary classification.
- Predictive modelling.
- Statistical model evaluation.
- Cross-validation.
- Hyperparameter optimization.
- Data preprocessing.
- Financial decision modelling.
- Model serialization.
- Separation of training and inference.
- Synthetic data generation.
- Business-oriented performance evaluation.

---

## Potential Real-World Applications

The underlying methodology is transferable to
several industries and analytical problems:

- Customer acquisition.
- Marketing campaign optimization.
- Financial services.
- Customer retention.
- Sales opportunity prioritization.
- Customer relationship management.
- Cost-sensitive classification.
- Business intelligence and decision support.

---

## Limitations

This project was developed within an academic
environment using simulated financial assumptions.

Additional validation would be required before
deploying the application in a production environment.

Potential considerations include:

- Probability calibration.
- Data quality monitoring.
- Model drift.
- Changing financial assumptions.
- Customer privacy.
- Model fairness.
- Production monitoring.
- Model governance.

---

## Source Code

[View Customer Contact Optimization Repository](https://github.com/Adam-Cole/customer-contact-optimization)

---

## About the Developer

**Adam Cole**

Bachelor of Computer Science  
Mount Royal University  
Graduating GPA: 3.93

[GitHub Profile](https://github.com/Adam-Cole) |
[Software Engineering Portfolio](../../README.md)