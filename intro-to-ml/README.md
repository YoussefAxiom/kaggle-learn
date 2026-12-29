# Intro to Machine Learning

The four ideas of the course, in order: pick the target, fit a model, measure it on rows it never saw, then look at the two scores to see underfitting and overfitting.

The notebook fits a stump (underfits), an unlimited tree (memorises), and a random forest, and fails if the forest does not beat the single tree on the validation split.

```bash
jupyter nbconvert --to notebook --execute --inplace intro-to-ml/notebook.ipynb
```

What it taught me: the training score is almost meaningless on its own. The unlimited tree scores far better on the rows it has seen and worse on the rows it has not, and only the second number is a fact about the model.
