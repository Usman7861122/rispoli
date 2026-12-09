# Form service

Small Python service (no extra packages) that receives the website forms and emails them through Amazon SES.
It also saves a copy of every message in `/var/log/rispoli-forms.jsonl`.

Setup steps are in the chat guide. Files:
- `form-server.py`: the service (port 3001, local only)
- `rispoli-forms.service`: systemd unit
- `rispoli-forms.env.example`: settings (sender, recipient, region, AWS profile)

Forms that use it: Contact page, Appointment page (`/appointment`), home page form. All post JSON to `/api/form`.
