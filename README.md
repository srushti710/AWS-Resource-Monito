# AWS Resource Monitor

A beginner-friendly Python project that monitors AWS EC2 instances and provides basic management actions.

## Features

- List EC2 instances
- Display instance ID, name, state, type, and public IP
- Start an EC2 instance
- Stop an EC2 instance
- Reboot an EC2 instance
- Uses Python and Boto3

## Technologies

- Python
- AWS EC2
- AWS CLI
- Boto3
- Linux

## Prerequisites

1. Python 3 installed
2. AWS account
3. AWS CLI installed
4. AWS credentials configured
5. IAM permissions for EC2 read/start/stop/reboot operations

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Configure AWS credentials:

```bash
aws configure
```

Verify the configuration:

```bash
aws sts get-caller-identity
```

## Run

```bash
python3 aws_resource_monitor.py
```

## Example

```text
=== AWS Resource Monitor ===

EC2 Instances
---------------------------------------------------------------------------
ID                     Name               State        Type           Public IP
---------------------------------------------------------------------------
i-0123456789abcdef0    MyServer           running      t2.micro       3.110.x.x

Enter an Instance ID to manage, or press Enter to exit:
```

## Resume Description

**AWS Resource Monitor – Python, AWS, Linux**

Developed a Python-based tool to monitor and manage AWS EC2 resources, reducing manual cloud administration tasks.

## Important

Only use this project with AWS resources you are authorized to manage. Start/stop/reboot actions can affect running workloads and may incur AWS charges.
