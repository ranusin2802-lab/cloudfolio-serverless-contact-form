# CloudFolio – Serverless Portfolio with Automated Deployment

**Week 2, Week 3 & Week 4 – AWS Internship at SkillMe**

## Project Overview

CloudFolio is an extension of my Week 1 Personal Portfolio Website.

In Week 2, I integrated a serverless contact form using AWS services. In Week 3, I enhanced the application with DynamoDB storage, IAM permissions, input validation, and error handling.

In Week 4, I improved the project by adding HTTPS through Amazon CloudFront and implementing automated website deployment using GitHub Actions.

## Technologies Used

- HTML, CSS and JavaScript
- Python
- Amazon S3
- Amazon CloudFront
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SES
- AWS IAM
- Amazon CloudWatch
- Git and GitHub
- GitHub Actions
- Boto3

## Architecture

```mermaid
flowchart TD
    A[User Browser] --> B[Amazon CloudFront - HTTPS]
    B --> C[Amazon S3 - Static Website]

    A --> D[Amazon API Gateway]
    D --> E[AWS Lambda]

    E --> F[Amazon DynamoDB]
    E --> G[Amazon SES]
    E --> H[Amazon CloudWatch Logs]

    I[Developer] --> J[GitHub Repository]
    J --> K[GitHub Actions]
    K --> L[IAM Deployment User]
    L --> C
    L --> B
```

### Architecture Explanation

- **Amazon CloudFront:** Delivers the portfolio website securely over HTTPS.
- **Amazon S3:** Stores static website files such as HTML and CSS.
- **Amazon API Gateway:** Receives contact form requests.
- **AWS Lambda:** Processes contact form submissions.
- **Amazon DynamoDB:** Stores contact form messages.
- **Amazon SES:** Sends email notifications.
- **Amazon CloudWatch:** Stores Lambda execution logs.
- **GitHub Actions:** Automates website deployment whenever code is pushed to the main branch.
- **AWS IAM:** Provides restricted permissions to the deployment user.

## Features

- Responsive portfolio website.
- HTTPS access through Amazon CloudFront.
- Static website hosting using Amazon S3.
- Contact form with name, email and message fields.
- Serverless backend using AWS Lambda.
- API integration using JavaScript Fetch API.
- Email notifications using Amazon SES.
- Contact form submissions stored in Amazon DynamoDB.
- UUID-based unique ID for each submission.
- Input validation and error handling.
- Least-privilege IAM permissions.
- API Gateway route and CORS configuration.
- Automated deployment using GitHub Actions.
- Automatic CloudFront cache invalidation after deployment.

## CI/CD Pipeline

The project uses GitHub Actions to automate website deployment.

### Deployment Workflow

1. Developer updates website files.
2. Changes are pushed to the GitHub `main` branch.
3. GitHub Actions workflow starts automatically.
4. AWS credentials are loaded securely from GitHub repository secrets.
5. Website files are uploaded to Amazon S3.
6. CloudFront cache is invalidated.
7. Updated website becomes available through the CloudFront HTTPS URL.

### GitHub Repository Secrets

The workflow uses these repository secrets:

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `AWS_REGION`
- `S3_BUCKET`
- `CLOUDFRONT_DISTRIBUTION_ID`

AWS credentials are stored in GitHub Secrets and are not included in the repository.

## Project URLs

**GitHub Repository:**

https://github.com/ranusin2802-lab/cloudfolio-serverless-contact-form

**CloudFront Website (HTTPS):**

https://d3d7p86lq1unja.cloudfront.net

## Key Learnings

- Understanding serverless architecture.
- Integrating API Gateway with Lambda.
- Storing application data using Amazon DynamoDB.
- Configuring least-privilege IAM policies.
- Sending emails using Amazon SES and Boto3.
- Implementing input validation and error handling.
- Hosting static websites using Amazon S3.
- Configuring HTTPS through Amazon CloudFront.
- Automating deployments using GitHub Actions.
- Managing AWS credentials securely using GitHub Secrets.
- Understanding CI/CD pipelines.

## Previous Project

This project extends my Week 1 portfolio website:

[Week 1 – Personal Portfolio Website](https://github.com/ranusin2802-lab/my-portfolio)

## Project Status

The contact form has been tested successfully, including DynamoDB storage and email notification.

The CloudFront HTTPS website is working, and GitHub Actions successfully deploys website updates to S3 and invalidates the CloudFront cache.

**Note:** Amazon SES was configured in Sandbox mode during testing. Sending emails to arbitrary visitors requires SES production access.

## Cleanup Instructions

To avoid unnecessary AWS charges after the internship, delete resources that are no longer required.

Before deleting the CloudFront distribution:

1. Disable the distribution.
2. Wait until its status is deployed.
3. Delete the distribution.

Also review and remove unused resources:

- CloudFront distribution
- S3 bucket and website files
- API Gateway API
- Lambda function
- DynamoDB table
- IAM deployment user and access keys
- Associated IAM policies and roles, if no longer needed
- CloudWatch log groups

Check the AWS Billing Dashboard after cleanup to review any remaining charges.

**Important:** Do not perform cleanup while the project is still being used or demonstrated.