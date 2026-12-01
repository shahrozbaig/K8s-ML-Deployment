
variable "cluster_name" {
  description = "Name of our Kubernetes cluster"
  type        = string
  default     = "minikube"
}

variable "driver" {
  description = "Minikube driver"
  type        = string
  default     = "docker"
}
