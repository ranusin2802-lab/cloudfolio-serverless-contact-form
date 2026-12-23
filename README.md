# CloudFolio – Serverless Portfolio Site with Contact Form

**Week 2 – DevOps Internship at SkillMe**

## Project Overview

This project is an extension of my Week 1 Personal Portfolio Website. In Week 2, I enhanced the portfolio by integrating a serverless contact form using AWS services.

## Technologies Used

- HTML, CSS and JavaScript
- Python
- AWS Lambda
- Amazon API Gateway
- Amazon SES
- AWS IAM
- Amazon CloudWatch

## Architecture

Portfolio Website → API Gateway → AWS Lambda → Amazon SES → Email Inbox

## Features

- Contact form with name, email and message fields
- Serverless backend using AWS Lambda
- API integration using JavaScript Fetch API
- Email notifications using Amazon SES
- API Gateway route and CORS configuration

## Key Learnings

- Understanding serverless architecture
- Integrating API Gateway with Lambda
- Working with IAM permissions
- Sending emails using Amazon SES and Boto3
- Testing and troubleshooting AWS services

  
## Live Project
Visit My Portfolio Website
http://ranu-my-portfolio-website-2026.s3-website.ap-south-1.amazonaws.com

## Previous Project

This project extends my Week 1 portfolio website:

[Week 1 – Personal Portfolio Website](https://github.com/ranusin2802-lab/my-portfolio)
## Internship

This project was built during the remote [AWS internship](https://www.skill-me-intern.in/internships/cloud-aws?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe AWS internship](https://img.shields.io/static/v1?label=SkillMe&message=AWS%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=2670)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=2670

## Project Status

The contact form and email notification workflow were successfully tested.

**Note:** Amazon SES was configured in Sandbox mode during testing. Sending emails to arbitrary visitors requires SES production access.
