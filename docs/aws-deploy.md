# Deploy to AWS S3 (access keys, no OIDC)

Every push to `main` runs `.github/workflows/deploy.yml`. It builds the site and copies `dist/` to the S3 bucket `rispoli-website`.

## One-time setup

1. **IAM user.** In AWS go to IAM, Users, Create user (for example `github-rispoli-deploy`). Give it no console access.
2. **Policy.** Attach this inline policy to the user:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": "arn:aws:s3:::rispoli-website"
    },
    {
      "Effect": "Allow",
      "Action": ["s3:PutObject", "s3:GetObject", "s3:DeleteObject"],
      "Resource": "arn:aws:s3:::rispoli-website/*"
    }
  ]
}
```

   If you use CloudFront, also allow `cloudfront:CreateInvalidation` on your distribution.
3. **Access key.** On the user, open Security credentials, Create access key, choose "Application running outside AWS". Copy both values.
4. **GitHub secrets.** In the repo go to Settings, Secrets and variables, Actions.
   - Secrets: `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`.
   - Variables: `AWS_REGION` (the bucket's region, for example `us-west-2`).
   - Optional variable: `CLOUDFRONT_DISTRIBUTION_ID`.
5. **Run it.** Actions tab, "Deploy to S3", Run workflow (or push to `main`).

## Showing the site

An S3 bucket does not show a website by itself. Pick one:

- **CloudFront (recommended).** HTTPS and a custom domain. Point an Origin Access Control at the bucket and set the default root object to `index.html`. Folder pages like `/contact/` need a small CloudFront Function that adds `index.html` to the request path.
- **S3 static website hosting.** Quick for testing, HTTP only. Turn on "Static website hosting" with `index.html` as the index document, and allow public read on the bucket.

Rotate the access key every so often, and never commit it to the repo.
