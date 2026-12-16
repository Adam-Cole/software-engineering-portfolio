# Customer Contact Optimization

### Business-driven machine learning and predictive analytics

**Adam Cole | Mount Royal University | COMP 3625 — Artificial Intelligence**

This project compares classification models to determine which customers should be contacted under a simulated marketing campaign's financial constraints. It separates model training, inference and synthetic input generation.

## Key findings

- 36,171 labelled records, 35 predictor features and no missing values.
- Four classifiers and five selectable model selection metrics.
- Random forest achieved $25,181.92 simulated net profit in a fresh untuned holdout comparison using scikit-learn 1.8.0.
- Logistic regression achieved higher classification accuracy but lower simulated profit.

![Profit comparison](charts/model-profit.png)

## Decision policy

Contact a customer only when predicted success probability is at least 0.30 and expected utility (`probability × 0.04 × balance − 10`) is positive.

## Documentation

- [Methodology](METHODOLOGY.md)
- [Results and limitations](RESULTS.md)
- [Source repository](https://github.com/Adam-Cole/customer-contact-optimization)

**Technologies:** Python, pandas, NumPy, scikit-learn, Git.

All financial results are simulated, not actual campaign revenue. The fresh benchmark is distinct from the original tuned experiment.
