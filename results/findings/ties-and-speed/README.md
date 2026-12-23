# Ties at the top, shared errors and speed

All of this comes from our own test outputs and speed runs.

## Found

**1. The top score is often tied by a much smaller model.** Tied means that the test items cannot tell them apart, not that they are equal.

| Task | Models | Tied with the best | Best is larger than the smallest tied model by |
|---|---:|---:|---|
| Speech recognition | 43 | 7 | 3.9 times |
| Reranking | 25 | 5 | 6.9 times |
| Segmentation from a prompt | 13 | 5 | 10.6 times |
| Scene segmentation | 21 | 5 | 1.0 times |

**2. Good speech recognizers make the same mistakes.** Among the ten best, a median of 53% (44 to 63) of word errors also appear, word for word, in at least two other kinds of model. Part of this may be the reference text, part may be shared training data. We cannot separate the two.

**3. Fifty test items are enough to pick a good model.** The pick closes 60 to 79% of the gap between a typical model and the best. They are not enough for the full order.

**4. Downloads are covered better than models.** 17% of small models with a download count have a score, and they get 51% (33 to 68) of downloads. One model holds 68% of the video downloads.

**5. 8-bit weights speed up some kinds of model and not others.** On the CPU: embeddings 2.07 times, rerankers 2.10, speech recognition 1.45, vision 1.34, text to speech 1.01. Of models stored in 16 bits, 88% of 72 got slower on newer Intel processors.

**6. Size tells you the speed of a language model, much less of others.** At equal size and computer, the middle 80% of language models differ 1.5-fold in speed, against 2.9 to 3.8-fold for image classifiers, embedders, speech recognizers and rerankers.

**7. Two different recognizers that agree are a free quality check.** They write the same text for a median 71% of clips. The error is 0.69% there and 5.8% on the rest.

## Limits

One English read-speech test of 500 clips. Language models ran as 4-bit files, the others as 32-bit PyTorch models. Some speeds were labelled 32-bit but ran in 16-bit; they are left out here ([details](../speed-and-memory/README.md)).

## Files

`results.json` has every number, and each result has its own table. To rerun: `pip install numpy pandas scipy statsmodels seaborn matplotlib jellyfish whisper-normalizer`, then `ATLAS_REPO=<this repository> python3 findings.py && python3 figures.py`. The tables here were made from the data of 2026-12-21, so a rerun on later data will differ a little.
