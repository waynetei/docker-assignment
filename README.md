# Docker Assignment - CSV Data Summary App

## Description
This application reads a CSV file containing student scores and uses the pandas library to calculate summary statistics. It prints the results to the terminal and also saves them to an output.txt file.

## Dependency used
    - pandas

## Files included
-main.py
-requirements.txt
-data.csv
-Dockerfile
-README.md
-output.txt

## How to build the Docker Image
docker build -t csv-summary-app

## How to run the Docker container
docker run --name csv-summary-container csv-summary-app

## Expected output
The program will display:
-number of students
-average math score
-average science score
-highest math score
-highest science score
-full dataset

It will also create an output.txt file with the same results

