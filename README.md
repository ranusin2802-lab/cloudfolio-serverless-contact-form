# Serverless Portfolio Contact Form

**Week 2 & Week 3 – AWS Internship at SkillMe**

## Project Overview

This project is an extension of my Week 1 Personal Portfolio Website. In Week 2, I integrated a serverless contact form using AWS services. In Week 3, I enhanced the application by adding DynamoDB storage, IAM permissions, input validation, and error handling.

## Technologies Used

- HTML, CSS and JavaScript
- Python
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SES
- AWS IAM
- Amazon CloudWatch
- Boto3

## Architecture

Portfolio Website → API Gateway → AWS Lambda → Amazon DynamoDB

AWS Lambda also integrates with Amazon SES to send email notifications.

## Features

- Contact form with name, email and message fields
- Serverless backend using AWS Lambda
- API integration using JavaScript Fetch API
- Email notifications using Amazon SES
- Contact form submissions stored in Amazon DynamoDB
- UUID-based unique ID for each submission
- Input validation for required fields and email format
- Message length limit of 1,000 characters
- Meaningful HTTP 400 and 500 error responses
- Least-privilege IAM permissions for DynamoDB access
- API Gateway route and CORS configuration

## Key Learnings

- Understanding serverless architecture
- Integrating API Gateway with Lambda
- Storing application data using Amazon DynamoDB
- Configuring least-privilege IAM policies
- Sending emails using Amazon SES and Boto3
- Implementing input validation and error handling
- Testing and troubleshooting AWS services using CloudWatch

## Previous Project

This project extends my Week 1 portfolio website:

[Week 1 – Personal Portfolio Website](https://github.com/ranusin2802-lab/my-portfolio)

## Project Status

The Lambda function was successfully tested for contact form submission, DynamoDB storage, and email notification.

**Note:** Amazon SES was configured in Sandbox mode during testing. Sending emails to arbitrary visitors requires SES production access.