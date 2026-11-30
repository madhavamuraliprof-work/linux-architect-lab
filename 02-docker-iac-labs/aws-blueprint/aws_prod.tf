# Real-World AWS EC2 + Security Group Blueprint (Reference)
provider "aws" {
  region = "ap-south-1" # Mumbai Region
}

resource "aws_security_group" "web_sg" {
  name        = "madhava-web-sg"
  description = "Allow SSH and HTTPS only"
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
