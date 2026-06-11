# Email Summarizer & Reply Drafter

Paste an email in, get a bullet-point summary and a ready-to-send reply draft — no inbox access, no OAuth, no setup beyond a Groq API key.

Built with Python + Groq (LLaMA 3.1 8B).

---

## What it does

1. Reads an email from `email.txt`
2. Summarizes it into 3–5 bullet points
3. Drafts a concise, professional reply
4. Writes both to `output.txt`

---

## Setup

**1. Clone the repo and install dependencies**
```bash
git clone https://github.com/dbachkar/email-summarizer.git
cd email-summarizer
pip install groq python-dotenv
```

**2. Create a `.env` file**
```
GROQ_API_KEY=your_key_here
```
Get a free key at [console.groq.com](https://console.groq.com).

**3. Add your email**

Paste the email text you want to process into `email.txt`.

**4. Run**
```bash
python email_summarizer.py
```

Output is saved to `output.txt`.

---

## Project structure

```
email-summarizer/
├── main.py          # Core logic
├── email.txt        # Input — paste your email here
├── output.txt       # Generated summary + reply (created on run)
├── .env             # API key (never commit this)
└── README.md
```

---

## Example output

**Input (`email.txt`):**
```
Hi, I wanted to follow up on the project timeline we discussed last week...
```

**Output (`output.txt`):**
```
SUMMARY:
- Sender is following up on last week's project timeline discussion
- Deadline has been moved up by two weeks
- Requesting confirmation of new deliverable dates by Friday
- Flagging dependency on the design team's sign-off

SUGGESTED REPLY:
Thank you for the update on the revised timeline. I can confirm the new
deliverable dates and will coordinate with the design team to ensure
sign-off is completed ahead of schedule. I'll send over a formal
confirmation by Friday.
```

---

## Notes

- Model used: `llama-3.1-8b-instant` via Groq — fast and free-tier friendly
- No email client integration; fully local and offline-safe
- To switch models, update the `model` field in `main.py`

---

## What's next (ideas)

- [ ] Gmail API integration to pull emails directly
- [ ] Tone selector for reply style (formal / casual / brief)
- [ ] CLI flag to summarize without drafting a reply
- [ ] Batch mode for multiple emails