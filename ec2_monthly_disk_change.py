import boto3
from datetime import datetime
from ec2_utils import ec2Utils


ec2_utils = ec2Utils()
ec2 = ec2_utils.create_ec2_client()
response = ec2_utils.create_ec2_instanse(ec2)
instance_id = response["Instances"][0]["InstanceId"]


response = ec2.describe_instances(  InstanceIds=[instance_id])
  

instance = response["Reservations"][0]["Instances"][0]

volume_id = instance["BlockDeviceMappings"][0]["Ebs"]["VolumeId"]



day_to_change = 29


if datetime.now().day == day_to_change:
    ec2_utils.get_disk_data_and_increase(ec2,volume_id,20)
else:
    print("no change")