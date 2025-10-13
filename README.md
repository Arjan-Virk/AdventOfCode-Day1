# AdventOfCode-Day1

This project contains a solution for Advent of Code 2023 Day 1, deployed as an AWS Lambda function using Terraform and GitHub Actions.

## What the code does

- **Reads a calibration document** (a string with multiple lines, each containing letters and digits).
- **Extracts the first and last digit from each line** and combines them to form a two-digit number.
- **Sums all these two-digit numbers** to get the final calibration value.
- Includes a lambda function to print and return the test input.
- Provides extra test cases to verify the logic.

## How to run locally

Run the script with Python:

```bash
python lambda.py
```

You will see the sum of calibration values for the test input and results of extra test cases.

## Infrastructure

This project uses Terraform to deploy the Lambda function to AWS with the following resources:

- **AWS Lambda Function**: Runs the Advent of Code solution
- **S3 Bucket**: Stores the Lambda deployment package
- **IAM Role**: Provides Lambda execution permissions
- **CloudWatch Log Group**: Stores Lambda function logs

### Manual Deployment

1. **Configure AWS credentials:**
   ```bash
   aws configure
   ```

2. **Initialize Terraform:**
   ```bash
   terraform init
   ```

3. **Plan the deployment:**
   ```bash
   terraform plan
   ```

4. **Apply the changes:**
   ```bash
   terraform apply
   ```

### Automated Deployment with GitHub Actions

The project includes a GitHub Actions workflow that automatically deploys the Lambda function when you push to the `main` branch.

#### Setup Instructions:

1. **Add AWS credentials to GitHub Secrets:**
   - Go to your GitHub repository
   - Navigate to **Settings** → **Secrets and variables** → **Actions**
   - Click **New repository secret** and add:
     - `AWS_ACCESS_KEY_ID`: Your AWS access key
     - `AWS_SECRET_ACCESS_KEY`: Your AWS secret key

2. **Push to main branch:**
   ```bash
   git add .
   git commit -m "Deploy Lambda function"
   git push origin main
   ```

3. **Monitor deployment:**
   - Go to the **Actions** tab in your GitHub repository
   - Watch the workflow progress
   - The Lambda function will be automatically deployed on success

#### Workflow Features:

- ✅ Automatic Lambda function packaging
- ✅ Terraform validation and formatting checks
- ✅ Infrastructure planning before deployment
- ✅ Automatic deployment to AWS
- ✅ Output of Lambda function ARN after deployment

## Requirements

- Python 3.11+
- Terraform 1.5.0+
- AWS CLI configured with appropriate credentials
- AWS IAM permissions for Lambda, S3, IAM, and CloudWatch