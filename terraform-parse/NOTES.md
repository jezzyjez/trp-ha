- Part 1 (API Service): Describe how you implemented the `Terraform-Parse` service. Include the framework/language you chose, how the API works, and how it translates the payload into Terraform code.
- Part 2 (Terraform): Describe the issues you found and how you approached improving them. Mention anything you think could still be enhanced.
- Part 3 (Helm): Explain the problems you encountered with the chart, how you addressed them, and how you validated your changes.
- Part 4 (System Behavior): Share your thoughts on how this setup might behave under load or in failure scenarios, and what strategies could make it more resilient in the long term.
- Part 5 (Approach & Tools): Outline the approach you took to complete the task, including any resources, tools, or methods that supported your work.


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

# Part 4 System Behavior

# Part 5 Approach & Tools
