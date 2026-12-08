# Final Exam Revision Sheet

## 1. All Important Formulas

| Concept | Formula |
|---|---|
| Learned kernel | $w^* = \arg\min_w \sum_i (wA_i-t_i)^2$ |
| Conv parameters | $(k^2 C_{{in}}+1)C_{{out}}$ |
| FC image-to-image parameters | $(HW)^2$ |
| Image tensor | $N \times C \times H \times W$ |
| ReLU | $\max(0,x)$ |
| Effective kernel | $k_{{eff}} = k+(k-1)(d-1)$ |
| Output dimension | $\lfloor (H+2p-k_{{eff}})/s \rfloor+1$ |
| Same padding (s=1, odd k) | $p=(k-1)/2$ |
| Input divisibility | $2^{{\text{{downsampling stages}}}}$ |

## 2. Important Differences to Remember

| Comparison | Key difference |
|---|---|
| Fixed vs Learned kernel | Manually designed vs data-optimized weights |
| Locality vs Sharing | Nearby connections vs same weights everywhere |
| FC vs CNN | All-to-all connections vs local shared connections |
| Max vs Average Pooling | Maximum value vs average value |
| Stride vs Dilation | Reduces spatial size vs increases kernel reach |
| Padding vs Dilation | Controls borders vs expands receptive footprint |