variable "aws_region" {
  description = "AWS region for resources"
  type        = string
  default     = "eu-west-2"
}

variable "bucket_name" {
  description = "Name of the S3 bucket for Lambda code"
  type        = string
  default     = "advent-of-code-lambda-bucket"
}

variable "function_name" {
  description = "Name of the Lambda function"
  type        = string
  default     = "AdventOfCodeDay1"
}
