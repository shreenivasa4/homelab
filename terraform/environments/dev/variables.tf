variable "project" {
  type        = string
  description = "Holds the project name where the resources will be deployed."
}

variable "environment" {
  type        = string
  description = "Holds the environment name where the resources will be deployed."
}

variable "region" {
  type        = string
  description = "Holds the region where the resources will be deployed."
}

variable "profile" {
  type        = string
  description = "Holds the profile to be used for authentication"
}

variable "vpc_cidr_block" {
  type        = string
  description = "Holds the CIDR block for the VPC."
}

variable "instance_tenancy" {
  type        = string
  description = "Holds the instance tenancy for the VPC."
}

variable "enable_dns_hostnames" {
  type        = bool
  description = "Holds the value for enabling DNS hostnames in the VPC."
}

variable "enable_dns_support" {
  type        = bool
  description = "Holds the value for enabling DNS support in the VPC."
}

variable "public_subnet_cidr_block" {
  type = map(object({
    cidr_block        = string
    availability_zone = string
  }))
  description = "Holds the CIDR block and availability zone for the public subnets."
}

variable "private_subnet_cidr_block" {
  type = map(object({
    cidr_block        = string
    availability_zone = string
  }))
  description = "Holds the CIDR block and availability zone for the private subnets."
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

variable "iam_role_max_session_duration" {
  type        = number
  description = "The maximum session duration in seconds for the role."
  default     = 3600

}

variable "iam_role_permissions_boundary" {
  type        = string
  description = "The ARN of the managed policy to use as the role's permissions boundary."
  default     = null
}

variable "iam_role_managed_policy_arns" {
  type        = set(string)
  description = "Set of managed policy ARNs to attach to the role."
  default     = []
}

variable "iam_role_inline_policies" {
  type        = map(string)
  description = "Map of inline policy names to JSON IAM policy documents."
  default     = {}
}
