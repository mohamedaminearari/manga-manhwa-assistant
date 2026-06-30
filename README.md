# Manga Manhwa Assistant

An end-to-end pipeline for automated comic panel translation from English to Arabic.

The system extracts text from stylized comic panels using EasyOCR, applies 
an LLM-based post-correction step to handle OCR errors introduced by 
non-standard fonts and complex layouts, then translates the result using 
the deep-translator library — chosen after evaluating multiple LLM-based 
translation approaches that didn't meet accuracy or latency requirements.

The backend is served via FastAPI and the frontend is built with React + shadcn/ui, 
designed for local deployment with iterative performance tuning.