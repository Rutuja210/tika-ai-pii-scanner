# Tika AI PII Demo

This project demonstrates how to scan documents using **Apache Tika** and analyze the extracted content using an **AI (LLM-based) approach** to detect Personally Identifiable Information (PII).

The aim is to show how AI can be used on top of Tika’s text extraction to identify sensitive data in a more flexible and context-aware way compared to only using hardcoded rules.

---

## What This Project Does

The application scans all files present in an input folder and supports multiple file formats such as PDF, text, Word, and Excel. Apache Tika automatically detects the file type and extracts readable text from each file. The extracted content is then analyzed using an LLM to identify PII such as names, email addresses, phone numbers, Aadhaar numbers, PAN numbers, driving license numbers, addresses, and emergency contact details. The detected information is saved in a CSV report.

---

## Project Structure
<img width="465" height="198" alt="image" src="https://github.com/user-attachments/assets/6598c52f-8393-43c7-890d-b9b6b38064ce" />

## Sample Output
<img width="507" height="273" alt="image" src="https://github.com/user-attachments/assets/de5ddd36-4380-42bd-a560-6896294eba7f" />
