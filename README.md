
# AWS Serverless Greeting App

## Project Overview
This project is a serverless greeting application developed using AWS services. Users can enter their name on a website and receive a personalized greeting.

## AWS Services Used
- Amazon S3 – Hosting the static website
- AWS Lambda – Executing Python backend code
- Amazon API Gateway – Providing an HTTP API endpoint

## Project Architecture
User -> Amazon S3 Website -> API Gateway -> AWS Lambda -> Greeting Response

## Technologies Used
- Python 3
- HTML and CSS
- Amazon S3
- AWS Lambda
- Amazon API Gateway

## Features
- Simple web interface
- Personalized greeting messages
- Serverless backend using AWS Lambda
- HTTP API integration using API Gateway

## How It Works
1. The user opens the website hosted on Amazon S3.
2. The user enters a name.
3. The website sends a GET request to API Gateway.
4. API Gateway invokes the Lambda function.
5. Lambda generates a personalized greeting.
6. The response is displayed on the website.

## Lambda Function
Runtime: Python 3.x

## API Route
GET /greet

## Project Screenshots

### 1. Live Website
![Live Website](screenshots/live-website.png)

### 2. AWS Lambda Test
![Lambda Test](screenshots/lambda-test.png)

### 3. API Gateway
![API Gateway](screenshots/api-gateway.png)

## Example Output
Hello Anant! Welcome to AWS Serverless Computing.

## Project Status
Successfully deployed and tested.
