terraform {
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
}
provider "aws" { region = var.aws_region }

resource "aws_s3_bucket" "data" {
  bucket = "risklens-data"
  tags   = { Project = "risklens" }
}
resource "aws_sagemaker_endpoint_configuration" "risklens" {
  name = "risklens-endpoint-config"
  production_variants {
    variant_name           = "primary"
    model_name             = "risklens-xgb"
    initial_instance_count = 2
    instance_type          = "ml.m5.xlarge"
  }
}
resource "aws_ecr_repository" "api" { name = "risklens-api" }
