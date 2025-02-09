# Large Language Models in Legislative Content Analysis: A Dataset from the Polish Parliament

## Overview
This repository contains research materials, datasets, and code related to the study titled **"Large Language Models in Legislative Content Analysis: A Dataset from the Polish Parliament."** The research focuses on the application of **Large Language Models (LLMs)** for analyzing legislative content within the Polish legal system, leveraging **Natural Language Processing (NLP)** techniques.

## Research Goals
The study aims to:
- Develop a **dataset** for analyzing Polish legislative content using LLMs.
- Design **three NLP tasks** to assess model performance:
  1. **PPC (Predict Paper Category)** - Multi-label classification of legislative documents.
  2. **PPO (Predict Paper Outcome)** - Predicting whether a legislative proposal requires amendments.
  3. **STP (Summarize The Paper)** - Automatic summarization of legislative drafts.
- Evaluate **different NLP models**, including Polish variants of BERT and GPT, based on classification and summarization accuracy.

## Dataset Details
The dataset was built using **official Polish government sources**, including the Sejm RP API and publicly available Sejm and Senate websites. It includes:
- **5,827** documents labeled for multi-label classification (PPC task).
- **2,233** legislative proposals for binary classification (PPO task).
- **1,325** legislative drafts with corresponding summaries (STP task).

## Models Evaluated
The study compares multiple LLMs, including:
- **BERT-based models:** HerBERT, PL-RoBERTa, RoBERTa
- **GPT-based models:** GPT2, PL-GPT2
- **Encoder-Decoder models (for summarization):** T5, BART, PLBart

## Repository Structure
- **/0_data_download_code/** - Data acquisition scripts. 
- **/1_datasets/** - Information of collected legislative datasets used for training and evaluation. To get the datasets itself please contact arkadiusz.brylkowski@gmail.com
- **/2_analysis_and_eval/** - Data preprocessing, model training, and evaluation scripts.

## Citation
If you use this dataset or research, please cite:
```
@article{brylkowski_klikowski_2025llm,
  title={Large Language Models in Legislative Content Analysis: A Dataset from the Polish Parliament},
  author={Brylkowski, Arkadiusz and Klikowski, Jakub},
  year={2025}
}
```

## Contact
For questions or collaboration, please contact:
- **Arkadiusz Brylkowski**: arkadiusz.brylkowski@gmail.com
- **Jakub Klikowski**: jakub.klikowski@pwr.edu.pl

