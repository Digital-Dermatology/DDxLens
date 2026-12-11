# DDxLens
 


## Reproduce the experiment

### 1. Install uv

macOS / Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

For Windows, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

### 2. Get the code and install the packages

```bash
git clone https://github.com/Digital-Dermatology/DDxLens.git
cd DDxLens
uv sync
```

### 3. Open the notebook

```bash
uv run --with jupyter jupyter lab DiseaseLevelAnalysis/image_based_differentials.ipynb
```

## DataExtraction

```
DataExtraction/
├── differential_extraction.ipynb
└── embedding_creation.ipynb
```

### differential_extraction.ipynb

Extracts the differential diagnoses of each case from two public datasets:

- **SCIN**: https://github.com/google-research-datasets/scin
- **Derm-DDx**: https://davidstutz.de/projects/dermatology-ddx-dataset/

### embedding_creation.ipynb

Creates image embeddings from a folder of images. Set the image folder
(`IMG_SOURCE`) and choose one of three encoders (`ENCODER`):

- **MONET**: https://huggingface.co/chanwkim/monet
- **DINOv3**: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- **SkinMap**: https://huggingface.co/Digital-Dermatology/SkinMap

## Differential Agreement between Expert Sources

```
DDxReference/
├── split_half_stability.ipynb
└── cross_source_agreement.ipynb
```

### split_half_stability.ipynb

Splits the cases of one dataset into two random halves and checks whether both
halves give the same differentials for each disease.

### cross_source_agreement.ipynb

Checks whether SCIN and Derm-DDx give the same differentials for each disease,
and compares both with the reference dermatology book.

### Additional source

- **Reference dermatology book**: *Differential Diagnosis for the Dermatologist*,
  Jackson and Nesbitt ([Link](https://link.springer.com/book/10.1007/978-3-540-75887-7))

## DiseaseLevelAnalysis

```
DiseaseLevelAnalysis/
└── image_based_differentials.ipynb
```

### image_based_differentials.ipynb

Uses precomputed image embeddings from three models (MONET, DINOv3 and SkinMap)
to calculate the similarity between diseases in three ways:

- **Centroid**: compares the average embedding of each disease.
- **Merging**: measures how much the variation grows when two diseases are merged.
  A small increase means they are similar.
- **Sub-centroid**: splits each disease into small groups and compares the closest
  groups.

## CaseLevelAnalysis

```
CaseLevelAnalysis/
└── caseembeddings.ipynb
```

### caseembeddings.ipynb

Each SCIN case has a main diagnosis and other possible diagnoses listed by
experts. We test whether the photo of a case helps to predict those other
diagnoses.

We try two methods:

- **10 similar images**: finds the 10 most similar photos and uses their diagnoses.
- **Ridge regression**: learns how the photo should change the prediction.

For each method, we compare three settings:

- **Prior**: uses only the main diagnosis, no photo.
- **Prior + photo**: also uses the photo of the case.
- **Substitution**: swaps the photo with one from another case with the same main
  diagnosis. If the photo really helps, this should do worse than the real photo.
