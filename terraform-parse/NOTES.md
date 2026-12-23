# Part 1 API Service
### Assumptions
The following are assumed when creating the terraform_parse service.
1. This will be used internally by other Engineer rather than a publicly available service.
2. Initial endpoints would supports single resource, such as s3 bucket, vpc, etc. This would then be use as a building block to build more complicated endpoints that would build a number of resources.
For example, an api gateway service/ecs service.

### Design Decision.
1. Language & Framework - Python & FastApi & Jinja
    - Python - Chosen primarily due to familiarity of the language
    - FastApi - Chosen for built-in validation via pydantic which can be useful for validating the input of terraform parse service
    - jinja2 - Template engine to build the 

2. Output - JSON - this gives us a lot of flexibility how we want to use the API later vs returning an actual file.
    - Multi file ouput, we can set keys as filenames.
    - Easier create test for the API endpoints.

### Implementation Details


# Part 2 Terraform
### Issues found.
1. Terraform was not set up to support multi environment.
2. S3 still uses acl which is considered a legacy feature and is set to public-read. If we want to serve assets publicly, we can go use Cloudfront + S3
3. Minor: Incorrect `node_group` in eks latest version.
4. cluster_name output uses eks.cluster_id instead of eks.cluster_name.
5. Incosistent Environment tag key.


### Changes
Note: Only the major changes are included below.
1. To support multiple environment the following changes has been applied:
   -  Moved: The eks resources to `module/eks` folder.
   -  Exposed the EKS configuration through variable for us to be able to have a different configuration per environment.
   -  Moved: s3 resource to `module/s3` folder
   -  Added: Environment suffix to s3 name.
   -  Added:  staging and production folders which reference the new eks module.
2. Hardened the s3 resource:
   - Removed: acl public-read.
   - Added: aws_s3_bucket_public_access_block.
   - Added: aws_s3_bucket_server_side_encryption_configuration.
   - Added: aws_s3_bucket_versioning.
3. Fixed: incorrect `node_group` input in the eks module.
4. Fixed: incorrect cluster_name output.
5. Fixed: Incosistent Environment tag key.


# Part 3 (Helm)
### Issues Found
1.  `backend-deployment.yaml` is malformed. it contains "\" at the beginning and everything is indented 4 spaces.
2.  Missing `selector:` in `backend-deployment.yaml` and `frontend-deployment.yaml`.
3.  Frontend service selector does not match Frontend Deployment.
4.  Nothing is templated, so helm does not use the values.yaml
5.  Backend is `hashicorp/http-echo` and not our service.

### Changes
1. Fixed: Issues 1-3 has been fixed
2. Update: The templates so that `values.yaml` is properly used.
3. Set the Backend service to use terrform-parse-service.

# Part 4 System Behavior
The terraform parse service is a stateless compute service which accepts a json, renders the HCL and return the results. 
Considering my assumption that this service will be used internally by engineering, we expect low traffic from the service. 
In case of failure, the blast radius is small and at worst case, nobody can generate new terraform configuration.

if we want to make this service resilient we can do the following:

1. Add cluster autoscaling to handle burst request.
2. Proper Obeservability like Prometheus + Grafana.
3. Use Canary/Blue-green deployment to avoid downtime when deploying new version of the service.



# Part 5 Approach & Tools
AI: claude code
IDE/EDITOR: neovim + LSP for python/terraform.

Part 1 API Service
 -  Before creating the API service, since the problem did not mentione in how this service will be used, I added some assumption which became the basis of designing the API service.
 -  Claude Usage:
    - Code assistant. Probably around 40/60, 60 claude generated.
    - Compare different 

Part 2 Terraform.
 - Familiarity with terraform made it easy to spot some of the issues in the terraform files. Neovim + terraform LSP also helps points errors in the terraform.
 - Claude Usage:
   - Use to generate some of the terraform file, for example the files under `terraform/production/*`.
   - Review the final changes in case i missed anything.

Part 3 Helm.
  - Since I am not an expert with Helm and Kubernetes, I rely with claude to understand Helm templates and its issues.
  - Changes made was made manually for me to fully understand them.


Note: Using Claude code has been part of my workflow and I mostly pass the works that I am already familiar with and that I can review properly.
For things I am unfamiliar with, I usually use Claude code as a learning or research tool.
