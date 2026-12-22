terraform {
  required_version = ">= 1.0.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 4.0"
    }
  }

  backend "s3" {
    bucket  = "tripla-terraform-state"
    key     = "production/eks/terraform.tfstate"
    region  = "ap-northeast-1"
    encrypt = true
  }
}
