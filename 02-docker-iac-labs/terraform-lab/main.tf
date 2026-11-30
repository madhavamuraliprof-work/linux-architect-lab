resource "local_file" "cloud_blueprint" {
  content  = "🏗️ Infrastructure provisioned by Madhava's Terraform IaC!"
  filename = "/tmp/terraform_infra.txt"
}
