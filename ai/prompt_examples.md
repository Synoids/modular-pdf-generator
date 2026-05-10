# AI Prompts for Document Generation

When using AI (like ChatGPT, Claude, or Gemini) to generate content for the Modular PDF Generator, use the following prompts to get predictable JSON output that directly works with the workspace.

## 1. Structured JSON Report Prompt

```text
You are an expert technical writer. I need you to generate a business report in JSON format conforming to the Modular PDF JSON Schema. 

The report should be about "Q3 Cloud Infrastructure Cost Analysis".
Include:
1. A cover page
2. An executive summary (paragraphs)
3. A warning callout about budget overruns
4. A table showing costs for AWS, GCP, and Azure
5. A concluding quote from the CTO

Return ONLY valid JSON.
```

## 2. Continuing an interrupted workflow

If the AI stops mid-generation because of length limits:

```text
You stopped at the middle of the "sections" array. Please continue outputting the JSON starting exactly from the last completed object in the "sections" array.
```
