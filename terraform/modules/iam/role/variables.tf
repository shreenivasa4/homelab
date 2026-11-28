variable "project_name" {
  type        = string
  description = "The name of the project."
}

variable "environment" {
  type        = string
  description = "The environment for the resources (e.g., dev, staging, prod)."
}

variable "iam_role_name" {
  type        = string
  description = "The name of the IAM role."
}

variable "iam_role_description" {
  type        = string
  description = "The description of the IAM role."
  default     = null
}

variable "iam_role_assume_role_policy" {
  type        = string
  description = "The assume role policy for the IAM role."
}

variable "iam_role_path" {
  type        = string
  description = "The path under which to create the IAM role."
  default     = "/"
}

variable "max_session_duration" {
  type        = number
  description = "The maximum session duration in seconds for the role."
  default     = 3600

}

variable "permissions_boundary" {
  type        = string
  description = "The ARN of the managed policy to use as the role's permissions boundary."
  default     = null
}

variable "managed_policy_arns" {
  type        = set(string)
  description = "Set of managed policy ARNs to attach to the role."
  default     = []
}

variable "inline_policies" {
  type        = map(string)
  description = "Map of inline policy names to JSON IAM policy documents."
  default     = {}
}
