---
title: Searching for Faint Dwarf Galaxies
context: VIDA · Course project
description: We fine-tuned a Vision Transformer on simulated CSST images and tested how well it identifies dwarf galaxy candidates at low false positive rates.
weight: 20
featured: true
image: sculptor.jpg
photo: true
alt: The faint stars of the Sculptor Dwarf Galaxy seen through the Wide Field Imager at La Silla.
caption: "Sculptor Dwarf Galaxy · [ESO](https://www.eso.org/public/images/eso1536a/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Cropped observation for context."
---
## Finding diffuse galaxies

A faint dwarf galaxy can be difficult to distinguish from fluctuations in the sky background. As the galaxy’s distance increases, fewer of its stars can be resolved individually. Some of their combined light can still be visible in the image.

I first explored this problem in a team project through Nanjing University’s Golden Seed programme. Later, in a course on artificial intelligence in astronomy, I took part in reproducing the candidate classification stage of [VIDA (Qu et al. 2025)](https://doi.org/10.1093/mnras/staf1586). The photograph above illustrates the science case. Our experiments used **simulated** images from the Chinese Space Station Telescope (CSST) study.

## From candidate images to scores

Our course project used one pair of public A/B datasets provided by the authors. We checked the cutouts, removed blank images, fine-tuned a pretrained ViT-Base model for each split and selected checkpoints by validation loss. We also trained a small convolutional network as a baseline. The networks differed in pretraining, input resolution and training budget, so their performance gap cannot be attributed to architecture alone.

## Can a threshold transfer to new images?

The false positive rate is the fraction of background candidates mistakenly classified as dwarf galaxies. Recall is the fraction of positive cutouts recovered. These two ways of evaluating the selected models answer different questions.

| Evaluation on simulated candidates | A | B |
|---|---:|---:|
| Best recall on the test ROC curve at FPR ≤ 0.1% | 85.26% | 85.85% |
| Test recall with a threshold fixed on validation data | 86.73% | 88.09% |
| Test false positive rate at that fixed threshold | 0.1905% | 0.1622% |

For example, the 0.1% target permits at most 28 false positives among 28,352 background cutouts in test set A. The threshold calibrated on the validation set yielded **54 false positives** on the test set. The higher recall came with more false alarms.

These figures describe the classification of candidates that had already been detected. Galaxies missed during source detection never reach the classifier, so the results do not measure survey completeness.

## Next steps

I would like to test how the threshold transfers across independent sky fields, and use injection and recovery experiments on real backgrounds to measure selection effects. Comparing representations from AstroCLIP with those from the ViT is a further possibility.

## Further reading

- Qu et al. (2025), [VIDA in the CSST survey](https://doi.org/10.1093/mnras/staf1586) · [Authors’ code and data](https://github.com/nemoqh77/VIDA-LV_dwarf_galaxy_detection).
- Dosovitskiy et al. (2021), [An Image Is Worth 16×16 Words](https://arxiv.org/abs/2010.11929).
- Parker et al. (2024), [AstroCLIP](https://doi.org/10.1093/mnras/stae1450).
