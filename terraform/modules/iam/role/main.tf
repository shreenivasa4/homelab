resource "aws_iam_role" "iam_role" {
  name                 = var.iam_role_name
  description          = var.iam_role_description
  assume_role_policy   = var.iam_role_assume_role_policy
  path                 = var.iam_role_path
  max_session_duration = var.max_session_duration
  permissions_boundary = var.permissions_boundary

  tags = {
    Name = "${var.project_name}-${var.environment}-${var.iam_role_name}"
  }
}

resource "aws_iam_role_policy_attachment" "managed" {
  for_each = var.managed_policy_arns

  role       = aws_iam_role.iam_role.name
  policy_arn = each.value
}

resource "aws_iam_role_policy" "inline" {
  for_each = var.inline_policies

  name   = each.key
  role   = aws_iam_role.iam_role.name
  policy = each.value
}
