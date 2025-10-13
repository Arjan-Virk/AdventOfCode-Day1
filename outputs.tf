output "lambda_function_name" {
  description = "Name of the Lambda function"
  value       = aws_lambda_function.advent_code_lambda.function_name
}

output "lambda_function_arn" {
  description = "ARN of the Lambda function"
  value       = aws_lambda_function.advent_code_lambda.arn
}

output "s3_bucket_name" {
  description = "Name of the S3 bucket storing Lambda code"
  value       = aws_s3_bucket.lambda_bucket.id
}

output "lambda_function_url" {
  description = "URL to invoke the Lambda function"
  value       = "Use AWS CLI: aws lambda invoke --function-name ${aws_lambda_function.advent_code_lambda.function_name} --payload '{\"action\":\"solve\"}' response.json"
}
