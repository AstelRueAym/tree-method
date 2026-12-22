# Bark checklists

Each node card carries its own Security and Usability lines. The project-wide checks live in the map's Bark sections. Each item is tagged:
- **[all]**: every project
- **[others]**: as soon as anyone besides the user uses it
- **[paid]**: as soon as people pay

## S. Security
- [all] Secrets (API keys, tokens, passwords) live in environment variables or in a `.env` file listed in `.gitignore`. Never put them in code, logs or commits. Rotate any secret that was ever committed.
- [all] Treat everything from outside as hostile: scraped pages, messages, uploads, URL parameters, files. Check type, size and format at the edge, before it reaches the logic.
- [all] Use parameterized SQL only. Never use `eval` or `exec` on input, and never use `shell=True` with input in the command.
- [all] Pin dependency versions and audit them with `pip-audit` or `npm audit`. Install only well-known packages, and double-check how the name is spelled.
- [all] Give each key only the permissions it needs.
- [all] Back up anything you can't regenerate, and test restoring it once.
- [others] Use proven sign-in from a provider or library; never build your own. Hash passwords with argon2 or bcrypt.
- [others] For every request, check on the server that this user may touch this record. Changing an ID in the URL must never show someone else's data.
- [others] Use HTTPS everywhere. Rate-limit sign-ups, logins, and anything that costs you money per call, such as AI or paid APIs.
- [others] Collect as little personal data as you can, know where it's stored, and be able to export or delete one user's data on request (GDPR in the EU).
- [others] Write a 5-line threat model: who might attack, what they'd want (data, free usage, money), and how you'd notice.
- [paid] Take payments only through a payment provider's hosted checkout, and never touch card numbers. Verify webhook signatures.

## U. Usability [others]
- Write down the main user and their main task in one sentence. Count the steps to finish that task, and cut every step that doesn't need to be there.
- Decide what a brand-new user sees first and how quickly they get a useful result. An empty screen should say what to do.
- Every error message says what happened and what to do next, in plain words. Never show a stack trace.
- Anything that takes longer than about a second shows progress.
- Sensible defaults mean nothing has to be set up before first use.
- Destructive actions ask for confirmation or can be undone.
- Cover the basics: readable text and contrast, works on a phone, works with a keyboard, alt text on images.
- Use the languages your users speak, with right-to-left layout for Arabic.
- Watch 3 real people use it without help, and fix every spot where they hesitate.
- Make it obvious how a user gets help.

## O. Operations
- [all] Know how it runs (scheduler, server, by hand), how you know it ran, and how you hear when it fails, e.g. through an alert message.
- [all] One failing branch doesn't take the others down: the wiring isolates each step and uses that node's fallback.
- [all] State that must survive a restart is saved to disk or a database, and the map names its owner.
- [all] One command runs every test.
- [others] The logs can answer "what broke, when, and for whom" without guessing.
- [others] Updates don't break existing users: stored data and contracts are versioned or migrated.

## M. Money and legal [paid]
These items prepare you for talking to a professional; they aren't legal or tax advice. Confirm them with an accountant or a lawyer before charging money.
- Know who pays, how much, and for what outcome. Back it with evidence: pre-sales, a waitlist, or users who agreed to a price.
- The cost of serving one user for a month (servers, paid APIs, AI tokens) is well below the price, and the free tier can't run up costs.
- Sort out business registration, invoicing, and VAT or sales tax for where you and your customers are. A merchant-of-record payment provider handles VAT for you; a plain payment processor leaves it to you.
- Every API, data source and site you depend on allows commercial use under its terms. Scraping sites that forbid it is a business risk: blocks, legal letters, or a product that dies overnight.
- Publish terms of service, a privacy policy, and a refund or cancellation policy. Add cookie consent if an EU site uses tracking cookies.
- Decide what you promise on support and uptime, and check that one person can really keep that promise.
