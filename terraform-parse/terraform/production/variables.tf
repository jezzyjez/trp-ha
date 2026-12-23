variable "aws_region" {
  type    = string
  default = "ap-northeast-1"
}

variable "vpc_id" {
  type        = string
  description = "VPC the EKS cluster is deployed into"
}

variable "subnet_ids" {
  type        = list(string)
  description = "Subnets for the EKS cluster and node groups"
}
