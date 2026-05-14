# Raman Spectra Analysis & Automation
By: Salahuddin

## 🔬 Project Overview
This repository contains Python-based tools designed for experimental physics, specifically for analyzing Raman spectra in laser-matter interaction. 

### Why this is useful:
In laser research, we often compare multiple energy levels (nJ). Manually plotting these in Origin or Excel takes hours. This script automates:
* **Automated Sorting:** Orders spectra by energy level (8.5nJ, 9nJ, etc.) using Regex.
* **Normalization:** Automatically scales intensity (0 to 1) for better peak comparison.
* **Spectral Visualization:** Uses scientific color maps (Turbo/Plasma) to show energy progression.

## 🛠 Features
* **Smart Sorting:** Custom logic to handle "Pristine" samples vs. numeric energy levels.
* **Batch Processing:** Handles any number of `.txt` files in a directory.
* **Publication Ready:** Outputs 150 DPI figures with LaTeX formatting for axes.

## 🚀 Future Vision
This is part of a larger project to build an **AI-driven diagnostic tool** for real-time laser processing monitoring.
