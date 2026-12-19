terraform {
  required_version = ">= 1.5.0"
}

variable "replicas" {
  type    = number
  default = 2
  validation {
    condition     = var.replicas >= 1 && var.replicas <= 5 && floor(var.replicas) == var.replicas
    error_message = "Choose a whole number from one to five."
  }
}

resource "terraform_data" "service" {
  input = var.replicas
}

output "count" {
  value = terraform_data.service.output
}
