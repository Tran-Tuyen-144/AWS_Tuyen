import json
from pathlib import Path


def check(condition, description):
    if not condition:
        raise SystemExit(f"FAIL {description}")
    print(f"PASS {description}")


def main():
    path = Path(__file__).with_name("hosting_template.json")
    resources = json.loads(path.read_text(encoding="utf-8"))["Resources"]
    bucket = resources["SiteBucket"]["Properties"]
    oac = resources["OriginAccess"]["Properties"]["OriginAccessControlConfig"]
    distribution = resources["Distribution"]["Properties"]["DistributionConfig"]
    policy = resources["SiteBucketPolicy"]["Properties"]
    origin = distribution["Origins"][0]
    behavior = distribution["DefaultCacheBehavior"]

    expected_public_settings = {
        "BlockPublicAcls": True,
        "IgnorePublicAcls": True,
        "BlockPublicPolicy": True,
        "RestrictPublicBuckets": True,
    }
    check(bucket["PublicAccessBlockConfiguration"] == expected_public_settings,
          "S3 blocks all four public access settings")
    check(bucket["OwnershipControls"]["Rules"] == [{"ObjectOwnership": "BucketOwnerEnforced"}],
          "S3 object ownership is bucket-owner enforced")
    check(origin["DomainName"] == {"Fn::GetAtt": ["SiteBucket", "RegionalDomainName"]}
          and origin["OriginAccessControlId"] == {"Ref": "OriginAccess"}
          and oac["OriginAccessControlOriginType"] == "s3"
          and oac["SigningBehavior"] == "always"
          and oac["SigningProtocol"] == "sigv4",
          "CloudFront uses the regional S3 endpoint and signs requests with OAC")
    check(distribution["DefaultRootObject"] == "index.html"
          and behavior["TargetOriginId"] == origin["Id"]
          and behavior["ViewerProtocolPolicy"] == "redirect-to-https",
          "CloudFront uses index.html and redirects HTTP to HTTPS")

    expected_statement = {
        "Effect": "Allow",
        "Principal": {"Service": "cloudfront.amazonaws.com"},
        "Action": "s3:GetObject",
        "Resource": {"Fn::Sub": "${SiteBucket.Arn}/*"},
        "Condition": {
            "StringEquals": {
                "AWS:SourceArn": {
                    "Fn::Sub": "arn:${AWS::Partition}:cloudfront::${AWS::AccountId}:distribution/${Distribution}"
                }
            }
        },
    }
    check(policy["Bucket"] == {"Ref": "SiteBucket"}
          and policy["PolicyDocument"]["Statement"] == [expected_statement],
          "bucket policy grants object reads to this CloudFront distribution")


if __name__ == "__main__":
    main()
