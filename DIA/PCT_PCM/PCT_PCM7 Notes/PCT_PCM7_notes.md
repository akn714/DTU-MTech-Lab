## Morpholocial Operations
Morphological operations are image-processing techniques that reshape and clean up objects in an image based on their geometry and structure.

### SE = Structuring Element.
In simple terms, a structuring element is a small shape/pattern that acts like a tool or stencil for morphological operations such as erosion and dilation.

### Binary Image
A binary image of a number picture in digital image analysis is a simplified black-and-white graphic where each pixel is restricted to exactly one of two values: 0 (black) or 1 (white).

![binary image](binary_image.png)

### Erosion
![erosion](erosion.png)

### Dilation
![dilation](dilation.png)

### Erosion and Dilation
![erosion and dilation](erosion_and_dilation.png)

### Opening and Closing
**Opening:** Erosion -> Dilation<br>
**Closing:** Dilation -> Erosion

```
Opening = remove small foreground details

Closing = fill small background gaps/holes
```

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