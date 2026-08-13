import boto3
from botocore.exceptions import ClientError, NoCredentialsError

def get_ec2_instances():
    ec2 = boto3.client("ec2")
    response = ec2.describe_instances()
    instances = []

    for reservation in response.get("Reservations", []):
        for instance in reservation.get("Instances", []):
            name = "N/A"
            for tag in instance.get("Tags", []):
                if tag["Key"] == "Name":
                    name = tag["Value"]

            instances.append({
                "id": instance["InstanceId"],
                "name": name,
                "state": instance["State"]["Name"],
                "type": instance["InstanceType"],
                "ip": instance.get("PublicIpAddress", "N/A")
            })

    return instances

def display_instances(instances):
    if not instances:
        print("No EC2 instances found.")
        return

    print("\nEC2 Instances")
    print("-" * 75)
    print(f"{'ID':<22} {'Name':<18} {'State':<12} {'Type':<14} {'Public IP'}")
    print("-" * 75)

    for item in instances:
        print(
            f"{item['id']:<22} {item['name'][:17]:<18} "
            f"{item['state']:<12} {item['type']:<14} {item['ip']}"
        )

def manage_instance(instance_id):
    ec2 = boto3.client("ec2")

    print("\n1. Start instance")
    print("2. Stop instance")
    print("3. Reboot instance")
    choice = input("Choose an action: ").strip()

    try:
        if choice == "1":
            ec2.start_instances(InstanceIds=[instance_id])
            print(f"Start request sent for {instance_id}.")
        elif choice == "2":
            ec2.stop_instances(InstanceIds=[instance_id])
            print(f"Stop request sent for {instance_id}.")
        elif choice == "3":
            ec2.reboot_instances(InstanceIds=[instance_id])
            print(f"Reboot request sent for {instance_id}.")
        else:
            print("Invalid choice.")
    except ClientError as error:
        print("AWS error:", error)

def main():
    print("=== AWS Resource Monitor ===")

    try:
        instances = get_ec2_instances()
        display_instances(instances)

        if instances:
            instance_id = input(
                "\nEnter an Instance ID to manage, or press Enter to exit: "
            ).strip()

            if instance_id:
                valid_ids = {item["id"] for item in instances}
                if instance_id in valid_ids:
                    manage_instance(instance_id)
                else:
                    print("Instance ID not found.")
    except NoCredentialsError:
        print("AWS credentials not found. Configure AWS CLI credentials first.")
    except ClientError as error:
        print("AWS error:", error)

if __name__ == "__main__":
    main()
