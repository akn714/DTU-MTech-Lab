### Lecture 29 – Quick Revision

- Residual learning predicts damage, not the clean image.
- Formula: $\hat{{y}} = x - R_\theta(x)$.
- Training target: $x-y$.
- Noise generally has a smaller standard deviation than the clean image.
- Linear models produce equivalent direct and residual solutions.
- Deep nonlinear models can benefit from residual learning.
- Multi-scale processing handles degradation at different sizes.
- Coarse-to-fine = restore large structures first, refine details later.

### Comparison Table: Non-blind vs Noise-range vs Blind

| Feature | Non-blind | Noise-range | Blind |
|---|---|---|---|
| Training noise | Fixed σ | Range of σ | No fixed σ assumption |
| Testing | Same σ expected | Within trained range | Unknown σ |
| Performance at training σ | Usually strongest | May be slightly lower | Depends on training |
| Flexibility | Low | Medium-high | High |