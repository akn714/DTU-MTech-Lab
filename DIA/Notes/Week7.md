## Revision
| Topic | Remember this |
|---|---|
| Erosion | Shrinks objects |
| Dilation | Expands objects |
| Opening | Removes small white specks |
| Closing | Fills small holes |
| Structuring Element | Small shape used for morphology |
| Connected Components | Identifies separate objects |
| 4-connectivity | Four direct neighbours |
| 8-connectivity | Includes diagonal neighbours |
| Area | Number of foreground pixels |
| Centroid | Centre of an object |
| Compactness | Measures shape irregularity |
| Image Fusion | Combines multiple images |
| Image Differencing | Finds pixel-level differences |
| Image Registration | Aligns images |
| Radiometric Normalisation | Adjusts intensity differences |
| MSE | Lower is better |
| PSNR | Higher is better |
| SSIM | Higher means more structural similarity |
| IoU | Measures segmentation overlap |
| Handcrafted Features | Designed by humans |
| Learned Features | Learned by neural networks |


## Important Formulas to Revise

| Concept | Formula |
|---|---|
| Opening | Erosion → Dilation |
| Closing | Dilation → Erosion |
| Compactness | $\frac{{P^2}}{{4\pi A}}$ |
| MSE | $\frac{{1}}{{MN}}\sum_{{i=1}}^M\sum_{{j=1}}^N (I-K)^2$ |
| PSNR | $10\log_{{10}}\left(\frac{{255^2}}{{MSE}}\right)$ |
| SSIM | Compares luminance, contrast and structure |
| IoU | $\frac{{Intersection}}{{Union}}$ |