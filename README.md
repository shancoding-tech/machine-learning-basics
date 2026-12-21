# Machine Learning Basics

This project contains practical Python examples of two fundamental types of Machine Learning:

1. **Supervised Learning**
2. **Unsupervised Learning**

The goal is to understand how machine learning algorithms learn from data and make predictions or discover patterns.

## 1. Supervised Learning – House Price Prediction

**File:** `supervised_learning.py`

This example uses **Linear Regression** to predict house prices based on house size.

Concepts covered:
- Training a model using input data (`X`) and output data (`y`).
- Using `model.fit(X, y)` to train the model.
- Understanding slope and intercept.
- Using `model.predict()` to predict house prices.

## 2. Unsupervised Learning – Customer Segmentation

**File:** `unsupervised_learning.py`

This example uses the **K-Means Clustering** algorithm to group customers based on their spending and shopping frequency.

Concepts covered:
- Learning from data without predefined labels.
- Grouping similar customers into clusters.
- Understanding `model.fit(X)`.
- Retrieving cluster assignments using `model.labels_`.
- Understanding cluster centres using `model.cluster_centers_`.

## Technologies Used

- Python 3.12+
- Scikit-learn

## Project Structure

```text
project-02-machine-learning-basics/
│
├── supervised_learning.py
├── unsupervised_learning.py
└── README.md
```

## Installation

Install Scikit-learn:

```bash
pip install scikit-learn
```

## Run the Examples

```bash
python supervised_learning.py
```

```bash
python unsupervised_learning.py
```

You can also run these examples using Google Colab.

## Learning Objective

To build a strong foundation in Machine Learning before progressing to more advanced topics such as Deep Learning, Generative AI, and AI Engineering.

---

**Note:** The datasets used in this project are small, illustrative examples created for learning purposes.
