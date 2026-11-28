# Conditional Probability and Bayes' Theorem

Conditional probability measures how likely an event A is when event B is known to have happened. It is written P(A | B) and computed as P(A and B) divided by P(B), provided P(B) is positive. For example, if a class has 20 students, 12 use Python and 8 use both Python and SQL, then among Python users the probability of also using SQL is 8/12.

Bayes' theorem reverses the conditioning direction. It computes P(H | E) = P(E | H) P(H) / P(E), where H is a hypothesis and E is observed evidence. In medical testing, a positive result does not automatically mean a patient has a disease: the disease's base rate (prior probability) also matters.

To solve a Bayes question, list the prior, likelihood, and total evidence probability before substituting values. Use a probability tree or a 2-by-2 table if there are two outcomes. Bayes' theorem is helpful in risk assessment, diagnosis, spam filtering, and Bayesian inference.
