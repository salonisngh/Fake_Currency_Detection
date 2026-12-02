# Fake Currency Detection Using Image Processing and AWS S3

A Python-based web application that analyzes currency note images and identifies possible fake notes using computer vision and image similarity techniques. The project also integrates **AWS S3** to securely store uploaded currency images.

## Features

- Upload currency note images through a Streamlit web interface.
- Select currency denominations (₹500 and ₹2000).
- Detect and compare currency features using OpenCV.
- Use ORB feature matching for image comparison.
- Use Structural Similarity Index (SSIM) to evaluate image similarity.
- Analyze security features such as bleed lines and the number panel.
- Display feature matching results and authentication analysis.
- Upload submitted images to AWS S3.
- Store uploaded images with unique object keys.
- Apply AES-256 server-side encryption to uploaded images.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Web Interface | Streamlit |
| Computer Vision | OpenCV |
| Image Processing | NumPy, Pillow |
| Image Similarity | Scikit-image (SSIM) |
| Cloud Storage | AWS S3 |
| AWS Integration | Boto3 |
| Encryption | SSE-S3 (AES-256) |

## Project Architecture

1. User selects a currency denomination.
2. User uploads a currency image through the Streamlit application.
3. The application uploads the original image to AWS S3.
4. AWS S3 stores the image with server-side encryption.
5. The application processes the image using OpenCV and image similarity techniques.
6. The application displays feature analysis and the authentication result.

## AWS S3 Integration

The project uses Amazon S3 for cloud-based image storage.

**Configuration:**
- Bucket name: `fake-currency-secure`
- AWS Region: `ap-southeast-2` (Asia Pacific – Sydney)
- Python SDK: Boto3
- Server-side encryption: AES-256 (SSE-S3)
- Storage folder: `currency-images/`

Uploaded images are assigned unique object keys to avoid filename conflicts.
![alt text](<mermaid-diagram (2).png>)

### Security Configuration

- S3 Block Public Access is enabled.
- AWS IAM permissions are used to control bucket access.
- Server-side encryption is enabled for uploaded objects.
- AWS credentials are configured locally and are not stored in the source code.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Aditi31kapil/Fake-Currency-Detection.git
cd Fake-Currency-Detection
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure AWS credentials

Install and configure the AWS CLI.

```bash
aws configure
```

Enter your AWS access key, secret access key, and region when prompted. Never upload your credentials to GitHub.

### 4. Run the application

```bash
python -m streamlit run model.py
```

Open the local URL displayed in your terminal to use the application.

## Repository Structure

```text
Fake-Currency-Detection/
│
├── model.py
├── s3_storage.py
├── requirements.txt
├── .gitignore
├── Dataset/
├── Fake Notes/
├── Fake_currency_detector.ipynb
├── Readme.md
└── fake_currency_detection_report.docx
```

## Future Improvements

- Add support for more currency denominations.
- Improve detection accuracy using larger and more diverse datasets.
- Add cloud-based image retrieval and management.
- Improve error handling and upload monitoring.
- Deploy the application on a cloud platform.

## Disclaimer

This project is developed for educational and experimental purposes. Its output should not be treated as official verification of currency authenticity.
