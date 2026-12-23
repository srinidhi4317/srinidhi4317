# My Machine Learning Learning Journey

These notes document the topics I have studied so far. They are beginner-friendly revision notes, and the examples are kept small so I can understand and modify them myself.

## 1. Artificial Intelligence, Machine Learning, and Deep Learning

- **Artificial Intelligence (AI):** the broad field of building systems that perform tasks associated with human intelligence.
- **Machine Learning (ML):** a part of AI in which systems learn patterns from data to make predictions or decisions.
- **Deep Learning (DL):** a part of ML that uses neural networks with multiple layers to learn complex patterns.

### Relationship

```text
Artificial Intelligence
└── Machine Learning
    └── Deep Learning
```

### Example

- AI: a system that can play chess.
- ML: an email spam classifier trained using examples of spam and non-spam messages.
- DL: an image-recognition system using a deep neural network.

**Remember:** every deep-learning system is a machine-learning system, and every machine-learning system is part of AI. The reverse is not necessarily true.

## 2. A Typical Machine Learning Workflow

1. **Define the problem:** decide what needs to be predicted or understood.
2. **Collect data:** gather relevant examples.
3. **Understand the data:** inspect columns, data types, missing values, distributions, and unusual observations.
4. **Preprocess the data:** handle missing values, duplicates, inconsistent values, and categorical features as needed.
5. **Explore and visualize:** use statistics and plots to find patterns and relationships.
6. **Split the data:** keep separate data for training and evaluation.
7. **Choose a model:** select an algorithm suitable for the task.
8. **Train the model:** let it learn patterns from training data.
9. **Evaluate the model:** measure performance on data it did not train on.
10. **Improve and communicate:** refine the approach and explain the results.

The workflow is iterative. Evaluation may show that earlier steps need to be revisited.

## 3. Data Visualization and Common Plots

Plots help reveal patterns that may be difficult to notice by looking only at raw values.

| Plot | What it helps us understand |
|---|---|
| Histogram | Distribution and frequency of a numerical variable |
| Box plot | Median, quartiles, spread, and potential outliers |
| Scatter plot | Relationship between two numerical variables |
| Bar chart | Comparison between categories |
| Line plot | Trends or changes across an ordered sequence, often time |
| Pie chart | Parts of a whole; best for a small number of categories |

### Choosing a plot

- One numerical variable: histogram or box plot.
- Two numerical variables: scatter plot.
- Comparing categories: bar chart.
- Showing change over time: line chart.

A plot is a tool for exploration, not proof that one variable causes another.

## 4. Python Foundations for ML

Python is widely used in machine learning because its readable syntax and ecosystem make it practical for data work and model development.

Python fundamentals worth being comfortable with:

- Variables and basic data types (int, float, str, bool).
- Lists, tuples, dictionaries, and sets.
- Conditions (if, elif, else).
- Loops (for, while).
- Functions, parameters, and return values.
- Importing and using modules.
- Basic file handling and exception handling.

### Small example: calculate the mean

```python
values = [10, 20, 30, 40, 50]

total = sum(values)
mean = total / len(values)

print("Mean:", mean)
```

### Small example: a reusable function

```python
def calculate_mean(values):
    if len(values) == 0:
        return None

    return sum(values) / len(values)


marks = [75, 80, 92, 68]
print(calculate_mean(marks))
```

## 5. Practice code

The accompanying plot_examples.py file demonstrates beginner-friendly plots using Matplotlib and plain Python lists. Run it in an environment where Matplotlib is installed:

```bash
python plot_examples.py
```

## Progress boundary

**Studied:** AI vs ML vs DL, the general ML workflow, introductory data visualization, and Python foundations required for ML.

**Not marked as completed yet:** supervised learning, unsupervised learning, reinforcement learning, NumPy, Pandas, model training, and model evaluation. These will be documented after studying and practising them.
