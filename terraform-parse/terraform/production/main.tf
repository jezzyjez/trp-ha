provider "aws" {
  region = var.aws_region
}

module "eks" {
  source = "../module/eks"

  environment  = "production"
  cluster_name = "tripla-production-eks"
  vpc_id       = var.vpc_id
  subnet_ids   = var.subnet_ids

  eks_managed_node_groups = {
    default = {
      min_size       = 3
      max_size       = 10
      desired_size   = 5
      instance_types = ["m5.large"]
      capacity_type  = "ON_DEMAND"
    }
  }
}

module "s3" {
  source = "../module/s3"

  environment = "production"
}
