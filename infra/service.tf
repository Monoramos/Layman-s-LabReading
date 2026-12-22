resource "aws_ecs_express_gateway_service" "app" {
  service_name            = "labexplainer"
  execution_role_arn      = aws_iam_role.execution.arn
  infrastructure_role_arn = aws_iam_role.infrastructure.arn
  health_check_path       = "/health"

  primary_container {
    image          = "${aws_ecr_repository.app.repository_url}:v1"
    container_port = 8080

    aws_logs_configuration {
      log_group         = aws_cloudwatch_log_group.app.name
      log_stream_prefix = "app"
    }
  }

  depends_on = [
    aws_iam_role_policy_attachment.execution,
    aws_iam_role_policy_attachment.infrastructure,
  ]

  lifecycle {
    ignore_changes = [primary_container[0].image]
  }
}