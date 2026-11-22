output "role_arn" {
  description = "The ARN of the IAM role."
  value       = aws_iam_role.iam_role.arn
}

output "role_name" {
  description = "The name of the IAM role."
  value       = aws_iam_role.iam_role.name
}

output "role_id" {
  description = "The role name, which is the Terraform resource ID."
  value       = aws_iam_role.iam_role.id
}

output "role_unique_id" {
  description = "The unique ID assigned by AWS to the IAM role."
  value       = aws_iam_role.iam_role.unique_id
}