resource "null_resource" "minikube_cluster" {

  triggers = {
    cluster_name = var.cluster_name
    driver       = var.driver
  }

  provisioner "local-exec" {
    command = "minikube start -p ${var.cluster_name} --driver=${var.driver}"
  }
}
