# Retail People Counter & Footfall Analytics Dashboard

## Overview

This project is a basic computer vision prototype that estimates customer footfall from retail entrance video footage. It uses OpenCV to detect moving people, count line-crossing events, save footfall logs, and display analytics through a Streamlit dashboard.

## Problem Statement

Retailers need to understand customer traffic patterns to optimize staffing, store layout, and operational decisions. This project demonstrates how video data can be converted into useful footfall analytics.

## Features

- Video-based movement detection
- Virtual line-crossing counter
- Footfall event logging to CSV
- Processed video output with bounding boxes and count display
- Streamlit analytics dashboard
- Traffic trend visualization
- Basic business insight summary

## Tech Stack

- Python
- OpenCV
- NumPy
- pandas
- Streamlit
- matplotlib

## Project Structure

```text
retail-people-counter-dashboard/
├── app.py
├── people_counter.py
├── data/
│   ├── sample_video.mp4
│   └── footfall_log.csv
├── outputs/
│   └── processed_video.mp4
├── requirements.txt
└── README.md