# Agent Guidelines & Project Philosophy

This document outlines the architectural guidelines, coding conventions, and project philosophy for AI agents and developers working on this local PDF Generation workspace.

## 🧠 Project Philosophy
- **Simplicity Over Complexity:** Prioritize a functional programming approach over deeply nested class-based object-oriented architectures. If a function can return a ReportLab `Flowable`, use a function.
- **Separation of Concerns:** Keep document data (JSON/Markdown) strictly separated from document layout (templates).
- **Data-Driven First:** Instead of creating a new Python script for every document, prefer adding new capabilities to the `json_document` or `markdown_document` templates.

## 🏛️ Architecture Guidelines

### Core Modules
- `core/components.py`: Functions returning ReportLab elements (Paragraph, Spacer, Cover Pages, Callouts).
- `core/tables.py`: Advanced table styling (zebra stripes, borders).
- `core/markdown.py`: Lightweight parser mapping markdown syntax to `core/components`.
- `core/themes.py`: Centralized style repository returning ReportLab `ParagraphStyle` dictionaries based on a theme string.

### The AI Workflow (`ai/`)
This project serves as an AI-friendly continuation tool. Agents should study `ai/structured_schema.json` and generate data conforming to it, rather than rewriting the `generate.py` logic.

## 🚫 Design Limitations & Restrictions
- **No Overengineering:** Avoid creating complex class hierarchies, plugin systems, or heavy abstractions. Stick to simple functional returns.
- **Minimal Markdown:** The markdown parser in `core/markdown.py` is intentionally minimal. Do not try to turn it into a full universal markdown engine. It only needs to support headings, bold/italics, lists, and quotes.
- **Maintain Portability:** Avoid absolute paths outside the workspace directory. Ensure `os.path.join` is used for cross-platform compatibility (Windows/macOS/Linux).
