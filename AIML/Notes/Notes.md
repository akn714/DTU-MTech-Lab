## End Sem (IMP)
Just sharing some important points for exam preparation:

*Units 4 & 5:*
- Prepare short notes and theoretical questions.
-  differentiation-based questions 
-Why, What, How questions may also be asked.

*Important numericals/topics:*
- Game Tree, Min-Max, Alpha-Beta Pruning
- Neural Network, Backpropagation
- Decision Tree
- Midsem Syllabus

Also, the mid term syllabus (Unit 1 and 2) needs be covered as it is.

### Batch Gradient vs Stochastic Gradient Descent
| Point | Batch Gradient Descent | Stochastic Gradient Descent |
|---|---|---|
| **Data used** | Uses the entire dataset to calculate each update. | Uses one training example at a time. |
| **Speed** | **Slow** — slower per update, especially for large datasets. | **Fast** — makes frequent and faster updates. |
| **Memory required** | **High** — needs to process the entire dataset at once. | **Low** — processes one example at a time. |
| **Accuracy of updates** | More stable and smooth updates. | Updates are noisy and fluctuate more. |
| **Convergence** | Usually converges smoothly toward a minimum. | Can fluctuate around the minimum but may reach a good solution faster. |


**Bellman Equation**
- https://www.geeksforgeeks.org/machine-learning/bellman-equation/?utm_source=perplexity
- https://shivang-ahd.medium.com/bellman-equation-and-value-iteration-in-dynamic-programming-609219f5d3e1

**Markov Decision Process**
- https://introml.mit.edu/notes/mdp.html?utm_source=perplexity
- https://uq.pressbooks.pub/mastering-reinforcement-learning/chapter/markov-decision-processes/

**Please go through the below video lectures on Minmax Algorithm and Alpha Beta Pruning:**
- https://youtu.be/Jc5lxIqzj5A?si=JnOPtCoQC5-_VT9Y
- https://youtu.be/jLOz69av-gY?si=RCFnqqS4RRgDtMbr
- https://youtu.be/a7gAn0xP2N4?si=hdcmGqTuJTl4kzb7
- https://youtu.be/jLOz69av-gY?si=RCFnqqS4RRgDtMbr

### Error, Conditions and Solutions
| Training error | Validation error | Condition | Solution |
|---|---|---|---|
| Low | Low | Good fit | No major changes needed. |
| Low | High | Overfitting | Regularization (L1/L2), dropout, more training data, early stopping, reduce model complexity. |
| High | High | Underfitting | Increase model complexity, add features, train longer, reduce regularization. |
| High | Low | Possible data mismatch / training difficulty | Check data distribution, data quality, augmentation, dropout and preprocessing. |

![underfitting_goodfit_overfitting](../imgs/underfitting_goodfit_overfitting.png)

**How to Construct Decision Tree:** https://www.youtube.com/watch?v=coOTEc-0OGw&list=PL4gu8xQu0_5K858LBik5BQfDVutvawEFU