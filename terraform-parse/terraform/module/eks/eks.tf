terraform {
  required_version = ">= 1.0.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 4.0"
    }
  }
}

module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "19.0.0"

  cluster_name            = var.cluster_name
  cluster_version         = var.cluster_version
  vpc_id                  = var.vpc_id
  subnet_ids              = var.subnet_ids
  eks_managed_node_groups = var.eks_managed_node_groups

  tags = {
    Environment = var.environment
  }
}
