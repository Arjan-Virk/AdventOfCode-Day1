terraform {
  backend "s3" {
    bucket = "advent-of-code-lambda-bucket-unique-12345"
    key    = "terraform/state"
    region = "eu-west-2"
  }
}

provider "aws" {
  region = var.aws_region
}

# S3 bucket to store Lambda deployment package
resource "aws_s3_bucket" "lambda_bucket" {
  bucket = var.bucket_name
  
  tags = {
    Name        = "Advent of Code Lambda Bucket"
    Environment = "dev"
  }
  
  lifecycle {
    prevent_destroy = true
  }
}

# Block public access to the S3 bucket
resource "aws_s3_bucket_public_access_block" "lambda_bucket_pab" {
  bucket = aws_s3_bucket.lambda_bucket.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
  
  lifecycle {
    prevent_destroy = true
  }
}

# S3 bucket versioning
resource "aws_s3_bucket_versioning" "lambda_bucket_versioning" {
  bucket = aws_s3_bucket.lambda_bucket.id
  versioning_configuration {
    status = "Enabled"
  }
  
  lifecycle {
    prevent_destroy = true
  }
}

# Upload Lambda code to S3
resource "aws_s3_object" "lambda_code" {
  bucket = aws_s3_bucket.lambda_bucket.id
  key    = "lambda_code.zip"
  source = "lambda_code.zip"
  etag   = filemd5("lambda_code.zip")
}

# IAM role for Lambda execution
resource "aws_iam_role" "lambda_exec" {
  name = "advent-of-code-lambda-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      }
    ]
  })
}

# Attach basic execution policy to Lambda role
resource "aws_iam_role_policy_attachment" "lambda_policy" {
  role       = aws_iam_role.lambda_exec.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Lambda function
resource "aws_lambda_function" "advent_code_lambda" {
  function_name = "AdventOfCodeDay1"
  s3_bucket     = aws_s3_bucket.lambda_bucket.bucket
  s3_key        = aws_s3_object.lambda_code.key
  handler       = "lambda_function.lambda_handler"
  runtime       = "python3.11"
  role          = aws_iam_role.lambda_exec.arn
  timeout       = 30

  depends_on = [
    aws_iam_role_policy_attachment.lambda_policy,
    aws_cloudwatch_log_group.lambda_logs,
  ]

  environment {
    variables = {
      ENVIRONMENT = "dev"
    }
  }
}

# CloudWatch Log Group
resource "aws_cloudwatch_log_group" "lambda_logs" {
  name              = "/aws/lambda/AdventOfCodeDay1"
  retention_in_days = 14
}
