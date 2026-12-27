# The request to give an AI

A good request has four parts: what, tools, rules and proof.

```
What:  Build a small expense tracker. I can add an expense with a name,
       an amount and a note, search my expenses, and mark one as private
       so it stays hidden.

Tools: Use Python, Flask and SQLite. Pack it with Docker.

Rules: Check everything the user types.
       Use a real web server, not Flask's practice server.
       Add a health check.
       Run as a normal user inside Docker, not as root.

Proof: Write tests for every feature.
```

An AI gives a slightly different answer every time. To follow the lessons, use the code in this folder.
