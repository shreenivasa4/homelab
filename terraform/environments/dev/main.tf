module "vpc" {
  source = "../../modules/vpc"

  project                   = var.project
  environment               = var.environment
  region                    = var.region
  vpc_cidr_block            = var.vpc_cidr_block
  instance_tenancy          = var.instance_tenancy
  enable_dns_hostnames      = var.enable_dns_hostnames
  enable_dns_support        = var.enable_dns_support
  public_subnet_cidr_block  = var.public_subnet_cidr_block
  private_subnet_cidr_block = var.private_subnet_cidr_block
}

module "iam_role" {
  source = "../../modules/iam/role"

  project_name                = var.project
  environment                 = var.environment
  iam_role_name               = var.iam_role_name
  iam_role_description        = var.iam_role_description
  iam_role_assume_role_policy = var.iam_role_assume_role_policy
  iam_role_path               = var.iam_role_path
  max_session_duration        = var.iam_role_max_session_duration
  permissions_boundary        = var.iam_role_permissions_boundary
  managed_policy_arns         = var.iam_role_managed_policy_arns
  inline_policies             = var.iam_role_inline_policies
}