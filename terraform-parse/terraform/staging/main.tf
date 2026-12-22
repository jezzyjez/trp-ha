provider "aws" {
  region = var.aws_region
}

module "eks" {
  source = "../module/eks"

  environment  = "staging"
  cluster_name = "tripla-staging-eks"
  vpc_id       = var.vpc_id
  subnet_ids   = var.subnet_ids
}

module "s3" {
  source = "../module/s3"

  environment = "staging"
}

