# DisassembleIQ

A laptop component recognition prototype connects an image prediction to a guide search and a visual dependency graph.

**Academic team project · B.M.S. College of Engineering · Kaveri K K and team**

## From a photo to a guide

1. **Classify the image.** The MobileNetV2 transfer learning pipeline used 8,424 photographs across 26 component classes.
2. **Retrieve evidence.** TF-IDF and cosine similarity rank guide passages for the component query.
3. **Show dependencies.** A NetworkX graph represents relationships between components. A Streamlit interface displays the predictions and supporting information.

## Limits

A single-image classifier can miss other parts in the frame. A component label alone cannot establish the laptop model or a safe disassembly procedure. Always check the model-specific manufacturer documentation.

## Run the standalone example

This text-only example ranks three invented component descriptions with TF-IDF and cosine similarity. It contains no repair instructions or trained image model. This is a separate illustration of one part of the project. It does not run the original application or reproduce the full experiments.

With Python 3.10 or later, open a terminal in this folder and run the following command. The example needs no packages or network connection.

```bash
python demo.py
```

### Example output

```text
0.881  SSD storage module
0.000  RAM memory module
0.000  Cooling fan
```
