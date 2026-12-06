---
title: Cyber Trident
sdk: gradio
app_file: app.py
python_version: "3.12"
---

# Cyber Trident: Multimodal AI Forensics & Security Analysis Platform

## 1. Overview
Cyber Trident is an AI forensics and threat analysis platform designed to detect synthetic media (audio and image), biometric spoofing, and social engineering attacks in audio and chat communications.

## 2. Core Objectives
- **Detect Multimodal Deepfakes:** Identify artificially generated audio and manipulated images created by generative AI systems.
- **Biometric Identity Authentication:** Verify known speakers using multi-dimensional acoustic profiling across 12 vocal tract and spectral feature channels.
- **Zero-Trust Communication Auditing:** Automatically transcribe audio and extract text from chat screenshots, auditing communication logs for PII exposure, pretexting, and social engineering.
- **Actionable Forensic Reporting:** Generate structured forensic reports, visual anomaly charts, and exportable JSON, Markdown, TXT, and SRT summaries.

## 3. Key Capabilities & Features

### 3.1. Multimodal Deepfake Detection
- **Audio Analysis Pipeline:** Deploys an ensemble of statistical forensics, classical pattern classification, temporal neural sequence modeling, and audio transformer evaluation to detect unnatural spectral flatness, high-frequency gaps, and temporal irregularities in speech.
- **Vision Image Analysis:** Scans image files using dual vision forensics classifiers to detect synthetic artifacts and anomalous noise profiles.
- **Digital Provenance:** Inspects image EXIF data, PNG headers, and raw binary manifests for embedded cryptographic watermarks and provenance metadata.

### 3.2. Biometric Speaker Verification & Diarization
- **Dual-Layer Verification:** Evaluates 12 distinct acoustic and embedding features to score the authenticity and identity of a speaker against enrolled profiles.
- **Speaker Diarization:** Clusters multi-speaker speech segments and cross-references them against enrolled biometric profiles.

### 3.3. Security Auditing Backends
- **Local Security Auditor:** Runs offline speech-to-text, OCR, and local inference on your machine.
- **Hack Club AI API (Hugging Face Spaces):** Optional cloud auditing via `https://ai.hackclub.com/proxy/v1` using Hugging Face Spaces Secrets.

## 4. Hugging Face Spaces Secrets
When deploying on Hugging Face Spaces, configure the following secret under **Space Settings -> Secrets** (the secret is only read inside the Hugging Face Spaces runtime and is never loaded locally):
- `HACKCLUB_AI_API_KEY`: Your Hack Club AI API key (`sk-hc-v1-...`).

## 5. Running Locally
```bash
.venv\Scripts\python.exe app.py
```
